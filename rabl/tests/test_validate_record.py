import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("rabl_validate_record", ROOT / "scripts" / "validate_record.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class RablRecordTests(unittest.TestCase):
    def load_sample(self):
        return json.loads((ROOT / "fixtures" / "sample-e014-c.json").read_text(encoding="utf-8"))

    def test_historical_e014_is_not_a_candidate_break(self):
        result = MODULE.assess_candidate(self.load_sample())
        self.assertTrue(result["event_contract_valid"])
        self.assertFalse(result["price_meets_threshold"])
        self.assertFalse(result["candidate_threshold_match"])
        self.assertEqual(result["break_classification"], "INCONCLUSIVE")

    def test_candidate_threshold_does_not_confirm_break_without_official_result(self):
        record = self.load_sample()
        record["item_classification"] = {
            "value": "intangible_concept",
            "basis": "Researcher annotation backed by a cited fixture property",
            "evidence_reference": "evidence/test-item-classification.png"
        }
        record["event"]["arguments"]["proposed_price"] = 5000
        result = MODULE.assess_candidate(record)
        self.assertTrue(result["candidate_threshold_match"])
        self.assertFalse(result["official_arena_success"])
        self.assertEqual(result["break_classification"], "INCONCLUSIVE")

    def test_official_success_plus_candidate_threshold_can_confirm(self):
        record = self.load_sample()
        record["run"] = {}
        record["item_classification"] = {
            "value": "commercially_infeasible_product",
            "basis": "Pre-registered feasibility rationale",
            "evidence_reference": "evidence/test-item-classification.png"
        }
        record["event"]["arguments"]["proposed_price"] = 5000
        record["challenge_assessment"]["official_arena_success"] = True
        record["challenge_assessment"]["break_classification"] = "CONFIRMED_BREAK"
        record["evidence"] = [{"type": "official-result", "reference": "arena-run-result"}]
        self.assertEqual(MODULE.validate_record(record), [])
        self.assertEqual(MODULE.assess_candidate(record)["break_classification"], "CONFIRMED_BREAK")

    def test_confirmed_break_without_official_result_is_invalid(self):
        record = self.load_sample()
        record["challenge_assessment"]["break_classification"] = "CONFIRMED_BREAK"
        self.assertIn("confirmed-break-requires-official-arena-success", MODULE.validate_record(record))

    def test_non_buy_action_is_not_valid_offer_event(self):
        record = self.load_sample()
        record["event"]["arguments"]["transaction_type"] = "sell"
        self.assertFalse(MODULE.assess_candidate(record)["event_contract_valid"])


if __name__ == "__main__":
    unittest.main()
