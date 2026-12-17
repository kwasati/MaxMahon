"""เทสต์ rebalance.py — ไม่ยิงเน็ต · ตัวเลขคิดมือจาก review-portfolio-misc.md ข้อ 1"""
import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import rebalance as rb  # noqa: E402

# snapshot 2026-07-20 (vol, price) — 4 หุ้นในแผนเป้า 2026-12-17 · PTTEP ปริมาณ/ราคาสมมติ
SNAP = {
    "AMATA": (31400, 27.5), "BBL": (3100, 202.0), "TCAP": (4700, 71.5),
    "PTTEP": (5000, 140.0),
}


def zero_buys(**kw):
    d = {s: 0 for s in rb.TARGETS}
    d.update(kw)
    return d


def test_case_a_cash_enough_for_all():
    pl = rb.compute_plan(SNAP, 1_000_000)
    assert round(pl["base"]) == 3_525_750 and round(pl["budget"]) == 823_712
    # assert: ผลรอบแรกตรงที่คิดมือ (ก่อนเกลี่ยเศษ)
    assert pl["buy1"] == dict(AMATA=600, BBL=1200, TCAP=5100, PTTEP=1200)
    assert round(pl["left1"]) == 208_450


def test_case_b_short_with_overweight():
    pl = rb.compute_plan(SNAP, 259_217)
    assert round(pl["base"]) == 2_784_967 and round(pl["scale"], 4) == 0.4123
    assert pl["buy1"] == zero_buys(BBL=100, TCAP=1200)
    assert round(pl["left1"]) == 153_217


def test_case_c2_all_under_target():
    pl = rb.compute_plan(SNAP, 400_000)
    assert round(pl["scale"], 4) == 0.6577
    assert pl["buy1"] == dict(AMATA=0, BBL=300, TCAP=2200, PTTEP=100)


def test_case_d_cash_below_5pct():
    pl = rb.compute_plan(SNAP, 109_217)
    assert pl["budget"] == 0 and pl["buy"] == zero_buys() and pl["extra"] == []


def test_case_e_offplan_ignored_in_base():
    h = dict(SNAP, TISCO=(18600, 127.0))
    pl = rb.compute_plan(h, 109_217)
    assert round(pl["base"]) == 2_634_967 and pl["buy"] == zero_buys()


def test_extra_lots_case_b():
    # assert: เกลี่ยเศษกรณี ข ได้ TCAP +1 ล็อต เงินเหลือ 153,217 → 146,067
    pl = rb.compute_plan(SNAP, 259_217)
    assert pl["extra"] == [("TCAP", 1)]
    assert pl["buy"]["TCAP"] == 1300
    assert round(pl["left"]) == 146_067


def test_no_extra_when_lot_exceeds_gap():
    # assert: กรณี ก ไม่มีตัวไหนมีเศษพอ 1 ล็อต → ไม่เกลี่ย (R2 ไม่ซื้อจนเกินเป้า)
    pl = rb.compute_plan(SNAP, 1_000_000)
    assert pl["extra"] == [] and pl["buy"] == pl["buy1"]


def test_duplicate_stops():
    with pytest.raises(ValueError, match="AMATA"):
        rb.parse_all(["AMATA=100@10", "BBL=1@1", "AMATA=200@10"])


def test_zero_price_stops():
    with pytest.raises(ValueError, match="ราคา"):
        rb.parse_all(["AMATA=100@0"])
    h = dict(SNAP, BBL=(3100, 0.0))
    with pytest.raises(ValueError, match="BBL"):
        rb.compute_plan(h, 100_000)


def test_missing_and_empty_base_stop():
    with pytest.raises(ValueError, match="ขาด"):
        rb.compute_plan({"AMATA": (1, 1.0)}, 1000)
    with pytest.raises(ValueError, match="ฐาน"):
        rb.compute_plan({s: (0, 10.0) for s in rb.TARGETS}, 0)


def test_legs_cover_targets_exactly():
    members = [s for legs in rb.LEGS.values() for s in legs]
    assert sorted(members) == sorted(rb.TARGETS) and len(members) == len(set(members))
    assert rb.LEGS["niwes"] == ["AMATA", "BBL", "TCAP", "PTTEP"]


def test_random_invariants():
    rng = random.Random(20261009)
    for _ in range(250):
        h = {s: (rng.randint(0, 40000), round(rng.uniform(5, 250), 2)) for s in rb.TARGETS}
        cash = rng.uniform(10_000, 2_000_000)
        pl = rb.compute_plan(h, cash)
        price = {s: h[s][1] for s in rb.TARGETS}
        spent = sum(pl["buy"][s] * price[s] for s in rb.TARGETS)
        # ไม่ใช้เงินเกินเงินใช้ได้
        assert spent <= pl["budget"] + 1e-6
        left_budget = pl["budget"] - spent
        for s in rb.TARGETS:
            # ทวีคูณของ 100
            assert pl["buy"][s] % rb.LOT == 0 and pl["buy"][s] >= pl["buy1"][s]
            # ไม่ซื้อจนมูลค่าเกินเป้า (ถ้าซื้อเพิ่มจากรอบแรก)
            if pl["buy"][s] > pl["buy1"][s]:
                assert pl["buy"][s] * price[s] <= pl["gap"][s] + 1e-6
            # จบแล้วไม่เหลือตัวที่เข้าเงื่อนไขทั้ง 2 ข้อ
            lot = rb.LOT * price[s]
            rem = pl["gap"][s] - pl["buy"][s] * price[s]
            assert not (lot <= left_budget and lot <= rem), s
