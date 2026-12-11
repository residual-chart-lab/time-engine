"""Check saved receipts, native input eligibility, and a fixed-head replay."""
import json
from pathlib import Path
import sys

from run06 import initial_state, next_context, play


def check(root):
    sys.path.insert(0, str(root.resolve() / "integrations" / "inquiry"))
    import rr61_study as study
    cycle = study.m.cycle
    initial = initial_state(study)
    first, row1 = play(study, initial, 3)
    second, row2 = play(study, first, 7)
    saved = json.loads(Path(__file__).with_name("receipts.json").read_bytes())
    assert saved == dict(rr61_input_sha256=study.INPUT_SHA, receipts=[row1, row2])
    addition = first.stock[7]
    assert addition not in initial.stock and first.stock[:-1] == initial.stock
    try:
        cycle.request_boundary(initial, addition)
    except ValueError as error:
        assert "published level-two stock item" in str(error)
    else:
        raise AssertionError("The new action was accepted before publication")
    assert first.outputs[-1].cell.beta[-1] == second.outputs[-1].cell.beta[0] == addition
    # Exercise the uninstrumented native entry point from the same states.
    for start, index, end in ((initial, 3, first), (first, 7, second)):
        assert cycle.run_round(start, next_context(study, start), start.stock[index]) == end
    other, control = play(study, first, 3)
    assert other.upper.live.accumulated == second.upper.live.accumulated
    return dict(before_publication="rejected", after_publication="accepted",
                same_operation_at_both_positions=True, uninstrumented_replays=2,
                fixed_head_control=control)


if __name__ == "__main__":
    print(json.dumps(check(Path(sys.argv[1])), indent=2))
