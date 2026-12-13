"""Choose gaps in two live RR62 paths and compare exact block products."""
import argparse
from fractions import Fraction as Q
import json
from math import prod
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent


def paths():
    sys.path.insert(0, str(ROOT / "integrations" / "inquiry"))
    import rr62_study as study
    from rr62_study import f, plant, prior, te

    spec = study.inputs()
    h = next(item for item in spec["histories"] if item["name"] == "keep")
    history = prior.previous.begin(h["mode"], h["contact"], gain=Q(h["gain"]))
    archive = f.Archive()
    entry = archive.register(history, tuple(map(Q, spec["envelope"])))
    frame = prior.Requirement(prior.diagonal(Q(-3, 4)))
    scope = f.Scope(entry.digest, frame)
    demand = f.assess(archive, entry, scope)
    resolved = f.resolve(archive, entry, scope, demand, f.Meter())
    result = {}
    for word in scope.words:
        run = plant.execute(archive, entry, scope, demand, resolved, word)
        trial, _, certified = plant.future(archive, entry, scope, demand, run)
        if not certified or trial.live.accumulated != prior.ONE:
            raise ValueError("RR62 future check failed")
        cell = run.terminal.cell
        state = cell.start
        trace = [prior.scalar(state.live.accumulated)]
        for operation in cell.beta:
            state = te.port.step(operation, state)
            trace.append(prior.scalar(state.live.accumulated))
        if state != run.closed_engine.upper:
            raise ValueError("RR62 replay mismatch")
        result[word] = dict(trace=trace, future=prior.scalar(trial.live.accumulated),
                            now=[prior.scalar(op.kernel(history.first.residue.internal_context))
                                 for op in cell.beta],
                            C=[prior.scalar(op.kernel(frame.context)) for op in cell.beta])
    return result


def compare(records, cuts, view):
    if cuts != sorted(set(cuts)) or any(i not in (1, 2, 3) for i in cuts):
        raise ValueError("Choose increasing gaps from 1, 2, 3")
    edges = [0, *cuts, 4]
    blocks = list(zip(edges, edges[1:]))
    def products(values):
        return [prod(values[i:j]) for i, j in blocks]
    a, b = (products(records[word][view]) for word in ("HHST", "HHTS"))
    return dict(view=view, cuts=cuts, HHST=a, HHTS=b, different=a != b)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cuts", type=int, nargs="*", help="gaps after steps, e.g. 2 3")
    parser.add_argument("--view", choices=["now", "C"], help="current or C at x=-3/4")
    parser.add_argument("--json", action="store_true", help="return exact rational values")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run with Python assertions enabled")
    records = paths()
    rows = [compare(records, cuts, view)
            for view in ([args.view] if args.view else ["now", "C"])
            for cuts in ([args.cuts] if args.cuts is not None else [[1, 2], [2, 3]])]
    if not args.json:
        for word, row in records.items():
            print(word, "  ".join(map(str, row["trace"])), "   certified", row["future"])
        print("\nView   Cuts    Comparison    Block products (rounded for display)")
        for row in rows:
            gaps = ",".join(map(str, row["cuts"])) or "-"
            label = "different" if row["different"] else "same"
            for k, word in enumerate(("HHST", "HHTS")):
                caption = f"{row['view']:6} {gaps:7} {label:12}" if k == 0 else " " * 27
                split = "".join(("|" if i in row["cuts"] else "") + ch
                                for i, ch in enumerate(word))
                print(caption, f"{split:8}", "  ".join(f"{float(q):.7g}" for q in row[word]))
        return
    print(json.dumps(dict(current={w: r["trace"] for w, r in records.items()},
                          certified_future={w: r["future"] for w, r in records.items()},
                          blocks=rows), default=str, indent=2))


if __name__ == "__main__":
    main()
