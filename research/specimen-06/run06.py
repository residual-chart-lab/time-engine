"""Replay an operator's chosen heads through the pinned native RR61 engine."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys
from unittest.mock import patch


def next_context(study, state):
    from live_flower import ExitResidue, ExitView
    exit_view = ExitView(state, ExitResidue(state.outputs[-1]))
    pair = study.m.te.pair
    return pair.connection_context(exit_view, pair.ConnectionSpec())[1]


def initial_state(study):
    inputs = study.load_inputs()
    spec = next(s for s in inputs["histories"] if s["name"] == "keep")
    m = study.m
    history = m.previous.begin(spec["mode"], spec["contact"], gain=Fraction(spec["gain"]))
    frame = m.Requirement(m.diagonal(Fraction(inputs["future_frames"][0]["x"])))
    run = m.execute_current(history, m.derive(history, frame), "HS",
                            -history.pair.shift, allow_control_test=True)
    state = run.closed_engine
    opened = m.cycle.accept_context(m.cycle.request_boundary(state), next_context(study, state))
    state = m.cycle.finish_current(opened)
    assert state.phase == "IDLE" and len(state.stock) == 7
    return state


def play(study, before, index):
    if not 0 <= index < len(before.stock):
        raise ValueError(f"Head {index} is outside the current stock of {len(before.stock)}")
    cycle = study.m.cycle
    head = before.stock[index]
    y = next_context(study, before)
    opened = cycle.accept_context(cycle.request_boundary(before, head), y)
    tested = []
    kernel = cycle.kernel

    def trace(word, context):
        tested.append(len(word))
        return kernel(word, context)

    with patch.object(cycle, "kernel", trace):
        after = cycle.finish_current(opened)
    if after.phase != "IDLE":
        raise ValueError(f"Native stop {after.phase} after head {index}")
    output = after.outputs[-1]
    endpoint = after.upper.live.accumulated
    assert endpoint == before.result and output.cell.beta[0] == head
    assert len(after.rounds) == 1 + len(before.rounds)
    row = dict(round=len(after.rounds), head=index, target=list(map(str, before.result)),
               endpoint=list(map(str, endpoint)), output_level=output.level,
               route=after.rounds[-1].route, stock_before=len(before.stock),
               stock_after=len(after.stock), tested_one=tested.count(1),
               tested_two=tested.count(2),
               executed_word=[after.stock.index(op) for op in output.cell.beta],
               events=[e.kind for e in after.events[len(before.events):]])
    return after, row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("te_root", type=Path)
    parser.add_argument("heads", type=int, nargs="+")
    args = parser.parse_args()
    sys.path.insert(0, str(args.te_root.resolve() / "integrations" / "inquiry"))
    import rr61_study as study
    state = initial_state(study)
    receipts = []
    for index in args.heads:
        state, row = play(study, state, index)
        receipts.append(row)
    print(json.dumps(dict(rr61_input_sha256=study.INPUT_SHA, receipts=receipts), indent=2))


if __name__ == "__main__":
    main()
