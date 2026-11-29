import pytest
import av.konghou as mod

CASES = [
    ("khq_pedal_sample", (1,)),
    ("khq_dual_clock", (1,)),
    ("khq_pedal_state", (1,)),
    ("khq_gain_segment", (1,)),
    ("khq_av_offset", (1,)),
    ("khq_event_order", (1,)),
    ("load_konghou", (1,)),
    ("build_konghou", (1,)),
    ("render_konghou", (1,)),
    ("validate_konghou", (1,)),
    ("metrics_konghou", (1,)),
    ("audit_konghou", (1,)),
    ("fallback_konghou", (1,)),
    ("determinism_konghou", (1,)),
    ("replay_konghou", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
