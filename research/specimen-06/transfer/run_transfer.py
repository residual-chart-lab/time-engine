"""Compare two origins of head 7 in each recipient, with one experimental admission."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import patch


def denied(cycle, recipient, head):
    try:
        cycle.request_boundary(recipient, head)
    except ValueError as exc:
        if str(exc) != 'the requested action must be a published level-two stock item':
            raise
        return True
    return False


def run(study):
    from run06 import initial_state, next_context, play
    cycle = study.m.cycle
    base = initial_state(study)
    branches = {i: play(study, base, i)[0] for i in (3, 0)}
    rows = []
    comparisons = []
    for receiver, state in branches.items():
        y = next_context(study, state)
        operations = []
        for origin, donor in branches.items():
            head = donor.stock[7]
            foreign = origin != receiver
            assert head.level == 2 and cycle.promote_word(head.cell) == head
            assert denied(cycle, state, head) == foreign
            if foreign:
                def admit_one(engine, op):
                    assert engine is state and op is head
                with patch.object(cycle, 'available', admit_one):
                    waiting = cycle.request_boundary(state, head)
            else:
                waiting = cycle.request_boundary(state, head)
            assert waiting.pending.stock_before is state.stock and waiting.stock is state.stock
            opened = cycle.accept_context(waiting, y)
            after = cycle.finish_current(opened)
            assert after.phase == 'IDLE' and len(after.rounds) == len(state.rounds) + 1
            trace = after.rounds[-1]
            assert trace.route == 'produced' and after.stock[:-1] == state.stock
            correction = after.stock[8]
            output = after.outputs[-1]
            assert output.level == 3 and output.cell.beta == (head, correction)
            assert trace.pending.issue.operation == correction
            assert after.upper.live.accumulated == state.result
            assert denied(cycle, after, head) == foreign
            wanted = trace.pending.plan.wanted_action
            assert correction.kernel(y) == wanted
            assert tuple(cycle.qmul(wanted, trace.pending.trial_response)) == state.result
            replay = cycle.decode(trace.pending.consumer_start, (head, correction), (state.result,))
            assert replay == trace.decoded
            operations.append(correction)
            rows.append(dict(recipient=receiver, head_origin=origin, foreign=foreign,
                             native_gate_rejects=foreign, route=trace.route,
                             head_kernel=list(map(str, head.kernel(y))),
                             trial_response=list(map(str, trace.pending.trial_response)),
                             correction_at_recipient_context=list(map(str, wanted)),
                             endpoint=list(map(str, after.upper.live.accumulated)),
                             stock=[len(state.stock), len(after.stock)], output_level=output.level,
                             events=[e.kind for e in after.events[len(state.events):]]))
        assert operations[0].kernel(y) != operations[1].kernel(y)
        comparisons.append(dict(recipient=receiver, new_operations_differ_at_same_context=True))
    return dict(input_sha256=study.INPUT_SHA,
                runtime_sha256=hashlib.sha256(Path(cycle.__file__).read_bytes()).hexdigest(),
                branch_keys='First head from the common seven-item stock',
                rows=rows, comparisons=comparisons)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help='also write the reproduced receipt here')
    args = parser.parse_args()
    if not __debug__:
        parser.error('Run with assertions enabled to validate the experiment.')
    te_root = Path(__file__).resolve().parents[3]
    sys.path[:0] = [str(Path(__file__).resolve().parents[1]),
                    str(te_root / 'integrations' / 'inquiry')]
    import rr61_study
    result = run(rr61_study)
    reference = Path(__file__).with_name('receipt.json')
    if result != json.loads(reference.read_bytes()):
        raise SystemExit('Replayed receipt differs from the saved specimen.')
    if args.out:
        args.out.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    from fractions import Fraction
    for r in result['rows']:
        print(r['recipient'], r['head_origin'], r['route'],
              float(Fraction(r['correction_at_recipient_context'][0])), r['endpoint'])
    print('Matched the saved receipt for all four closures and both comparisons.')
