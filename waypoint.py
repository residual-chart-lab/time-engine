"""Mark a gap in a Time Engine notebook and return to it with a new reading."""
import argparse
from contextlib import closing
import json
from pathlib import Path
import re
import sys

HOST = Path(__file__).resolve().parent / "research" / "continuity-preview-v001"
sys.path.insert(0, str(HOST))
import continuity as host

MARK = "te-waypoint-v1"
RETURN = "te-waypoint-reading-v1"


def nonblank(value):
    if not value.strip():
        raise argparse.ArgumentTypeError("Supply text")
    return value


def source_id(value):
    if not re.fullmatch(r"s[0-9]{6,12}", value) or value != f"s{int(value[1:]):06d}":
        raise argparse.ArgumentTypeError("Use a captured source ID such as s000025")
    return value


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, required=True)
    commands = parser.add_subparsers(dest="command", required=True)
    index = commands.add_parser("list", help="list recent marks and readings, newest first")
    index.add_argument("--limit", type=int, default=8)
    mark = commands.add_parser("mark", help="place a question after a captured source")
    mark.add_argument("--after", required=True, type=source_id)
    mark.add_argument("--question", required=True, type=nonblank)
    mark.add_argument("--retrospective", action="store_true", help="place the mark in hindsight")
    read = commands.add_parser("read", help="open a mark or a later reading and its originals")
    read.add_argument("--id", required=True)
    read.add_argument("--radius", type=int, choices=range(9), default=1,
                      help="extra captured sources on either side of the anchor")
    again = commands.add_parser("reread", help="add a separate reading linked to a mark")
    again.add_argument("--mark", required=True)
    again.add_argument("--source", action="append", type=source_id, default=[],
                       help="bind another original, repeat for up to seven")
    again.add_argument("--reading", required=True, type=nonblank)
    again.add_argument("--next", type=nonblank, help="next action in your own words")
    for command in (mark, again):
        command.add_argument("--id", required=True)
        command.add_argument("--actor", required=True, type=nonblank)
        command.add_argument("--role", choices=("main", "shelf", "user"), default="main")
    return parser.parse_args()


def operate(args, ws, con, backend):
    def load(identifier):
        note = host.read_note(ws, con, backend, identifier)["payload"]
        request = note["request"]
        kind = request["payload"].get("schema")
        if kind not in (MARK, RETURN):
            raise ValueError("Select a waypoint or a waypoint reading")
        return dict(id=identifier, actor=request["actor"], role=request["actor_role"],
                    recorded_at=note["intake_received_at"], reading_time=request["reading_time"],
                    sources=request["sources"], links=request["links"], payload=request["payload"])

    def anchor(item):
        if item["payload"]["schema"] != MARK or len(item["sources"]) != 1:
            raise ValueError("Select the original mark")
        return source_id(item["sources"][0])

    if args.command == "list":
        if args.limit < 1:
            raise ValueError("Choose a positive limit")
        items = []
        for row in con.execute("SELECT i.id,i.request FROM intake i JOIN receipts r USING(id) ORDER BY i.seq DESC"):
            if json.loads(row["request"])["payload"].get("schema") in (MARK, RETURN):
                items.append(load(row["id"]))
                if len(items) == args.limit:
                    break
        return items

    if args.command == "read":
        item = load(args.id)
        mark = item if item["payload"]["schema"] == MARK else load(item["links"][0])
        center = int(anchor(mark)[1:])
        neighbors = [f"s{r[0]:06d}" for r in con.execute(
            "SELECT seq FROM sources WHERE seq BETWEEN ? AND ? ORDER BY seq",
            (center - args.radius, center + args.radius))]
        ids = sorted(set(neighbors + item["sources"]), key=lambda s: int(s[1:]))
        result = dict(mark=mark, context_ids=neighbors,
                      originals=[host.source_record(con, sid) for sid in ids])
        if item is not mark:
            result["rereading"] = item
        return result

    if args.command == "mark":
        sources, links = [args.after], []
        payload = dict(schema=MARK, question=args.question)
        timing = "retrospective" if args.retrospective else "current"
    else:
        sources = list(dict.fromkeys([anchor(load(args.mark)), *args.source]))
        links = [args.mark]
        payload = dict(schema=RETURN, reading=args.reading)
        if args.next:
            payload["next"] = args.next
        timing = "retrospective"
    request = dict(id=args.id, kind="reading", actor=args.actor, actor_role=args.role,
                   sources=sources, links=links, reading_time=timing, payload=payload)
    if host.status(ws, con)["pending"]:
        raise ValueError("Resolve pending continuity notes before adding a waypoint")
    host.submit(con, request)
    host.drain(ws, con, backend)
    return load(args.id)


def main():
    args = arguments()
    ws = args.workspace.resolve()
    try:
        if not (ws / "archive.sqlite3").is_file():
            raise ValueError("Open an initialized continuity workspace")
        with host.host_lock(ws):
            config = json.loads((ws / "CONFIG.json").read_bytes())
            if config["schema"] != host.SCHEMA:
                raise ValueError("Unexpected continuity version")
            # Use the packaged implementation with the notebook's pinned fingerprint.
            config["backend_entry"] = str(HOST / "open_use" / "te_use.py")
            backend = host.load_backend(config)
            with closing(host.database(ws)) as con:
                result = operate(args, ws, con, backend)
        print(json.dumps(dict(ok=True, result=result), ensure_ascii=False, indent=2))
    except Exception as exc:
        print(json.dumps(dict(ok=False, error=type(exc).__name__, reason=str(exc),
                              recovery="Inspect continuity status and pending intake before retrying."),
                         ensure_ascii=False))
        raise SystemExit(2)


if __name__ == "__main__":
    main()
