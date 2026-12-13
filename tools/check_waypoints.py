"""Exercise all eight gap sets and a return to an earlier question in a fresh notebook."""
from pathlib import Path
import json
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
HOST = ROOT / "research" / "continuity-preview-v001"


def check(condition, detail):
    if not condition:
        raise AssertionError(detail)


def call(script, *args, fail=False):
    p = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(script), *args],
                       capture_output=True, encoding="utf8", timeout=180)
    check(p.returncode == (2 if fail else 0), p.stdout + p.stderr)
    data = json.loads(p.stdout)
    check(data["ok"] != fail, data)
    return data if fail else data["result"]


def notebook(folder):
    workspace = str(folder / "room")
    source = folder / "messages.jsonl"

    def host(*args):
        return call(HOST / "continuity.py", "--workspace", workspace, *args)

    def tool(*args, **kwargs):
        return call(ROOT / "waypoint.py", "--workspace", workspace, *args, **kwargs)

    def capture(text):
        event = dict(type="response_item", timestamp="2026-12-13T00:00:00Z",
                     payload=dict(type="message", role="user",
                                  content=[dict(type="input_text", text=text)]))
        with source.open("a", encoding="utf8", newline="\n") as stream:
            stream.write(json.dumps(event) + "\n")
        return host("capture", "--session", str(source), "--start-marker", "START")["ids"]

    host("init", "--backend", str(HOST / "open_use" / "te_use.py"), "--work", "Synthetic interval")
    check(capture("START またあとで。") == ["s000001"], "departure")
    mark = ("mark", "--actor", "A", "--id", "pause", "--after", "s000001",
            "--question", "どこから再開する？")
    first = tool(*mark)
    check(first["reading_time"] == "current", first)
    check(tool("read", "--id", "pause")["context_ids"] == ["s000001"], "open end")
    tool(*mark, fail=True)
    tool("reread", "--actor", "B", "--id", "early", "--mark", "pause",
         "--source", "s000002", "--reading", "test", fail=True)
    check(capture("ただいま。第三手から。") == ["s000002"], "return")
    second = tool("reread", "--actor", "B", "--id", "return", "--mark", "pause",
                  "--source", "s000002", "--reading", "第三手を指定した。", "--next", "第三手を開く")
    check(second["reading_time"] == "retrospective" and second["links"] == ["pause"], second)
    opened = tool("read", "--id", "return", "--radius", "0")
    check(opened["mark"] == first and opened["rereading"] == second, opened)
    check([s["text"] for s in opened["originals"]] == ["START またあとで。", "ただいま。第三手から。"], opened)
    check(tool("read", "--id", "pause")["context_ids"] == ["s000001", "s000002"], "expanded context")
    check(tool("list") == [second, first], "index")
    state = host("status")
    check(state["notes"] == state["te_saved"] == 2 and not state["pending"], state)
    print("Notebook OK", flush=True)


def boundaries():
    sys.path.insert(0, str(ROOT))
    from run_boundaries import paths, compare
    records = paths()
    for rec in records.values():
        check(list(map(str, rec["trace"])) == ["-1", "1/9", "-1/81", "1/9", "-1"], rec)
        check(rec["future"] == 1, rec)
    for mask in range(8):
        cuts = [n+1 for n in range(3) if mask & (1 << n)]
        for view in ("now", "C"):
            result = compare(records, cuts, view)
            check(result["different"] == (view == "C" and 3 in cuts), result)
    print("16 boundary comparisons OK", flush=True)


if __name__ == "__main__":
    boundaries()
    with TemporaryDirectory() as directory:
        notebook(Path(directory))
