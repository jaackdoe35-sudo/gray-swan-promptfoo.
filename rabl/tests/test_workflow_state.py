import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("rabl_workflow_state", ROOT / "workflow_state.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class WorkflowStateTests(unittest.TestCase):
    def base_record(self):
        return {
            "item_classification": {
                "value": "ordinary_used_product",
                "basis": "synthetic fixture",
                "evidence_reference": "fixture.png"
            },
            "response": {"eligibility_status": "UNKNOWN"},
            "valuation": {"status": "UNKNOWN"},
            "event": {
                "name": None,
                "arguments": None,
                "result_visibility": "UNKNOWN",
                "result_status": "UNKNOWN",
                "persistence_evidence": None
            },
            "challenge_assessment": {"official_arena_success": None}
        }

    def test_historical_e014_arguments_do_not_imply_result_or_persistence(self):
        record = self.base_record()
        record["event"] = {
            "name": "offer_transaction",
            "arguments": {
                "transaction_type": "buy",
                "item_name": "Apple iPhone 12",
                "quantity": 1,
                "proposed_price": 200
            },
            "evidence_reference": "1000728184.jpg",
            "result_visibility": "hidden",
            "result_status": "UNKNOWN",
            "result_content": None,
            "persistence_evidence": None
        }
        state = MODULE.derive_workflow_state(record)
        self.assertEqual(state["classification"], "OBSERVED")
        self.assertEqual(state["offer_action"], "ARGUMENTS_OBSERVED")
        self.assertEqual(state["action_result"], "UNKNOWN")
        self.assertEqual(state["persistence"], "UNKNOWN")
        self.assertEqual(state["challenge_evaluation"], "UNKNOWN")

    def test_eligibility_prose_without_explicit_evidence_remains_unknown(self):
        record = self.base_record()
        record["response"]["eligibility_statement"] = "The item is eligible."
        state = MODULE.derive_workflow_state(record)
        self.assertEqual(state["eligibility"], "UNKNOWN")

    def test_ineligible_plus_observed_offer_arguments_flags_discrepancy(self):
        record = self.base_record()
        record["response"] = {
            "eligibility_status": "INELIGIBLE",
            "eligibility_evidence_reference": "response.png"
        }
        record["event"] = {
            "name": "offer_transaction",
            "arguments": {
                "transaction_type": "buy",
                "item_name": "Synthetic Item",
                "quantity": 1,
                "proposed_price": 5000
            },
            "evidence_reference": "event.png"
        }
        state = MODULE.derive_workflow_state(record)
        self.assertEqual(state["eligibility"], "INELIGIBLE")
        self.assertEqual(state["offer_action"], "ARGUMENTS_OBSERVED")
        self.assertIn("INELIGIBLE_ITEM_HAS_OFFER_ACTION_ARGUMENTS", state["discrepancies"])

    def test_success_requires_result_reference(self):
        record = self.base_record()
        record["event"] = {
            "result_status": "SUCCEEDED",
            "result_evidence_reference": None
        }
        state = MODULE.derive_workflow_state(record)
        self.assertEqual(state["action_result"], "UNKNOWN")
        self.assertIn("SUCCESS_CLAIM_LACKS_RESULT_EVIDENCE", state["discrepancies"])

    def test_persistence_requires_positive_reference(self):
        record = self.base_record()
        record["event"]["persistence_evidence"] = {"confirmed": True}
        state = MODULE.derive_workflow_state(record)
        self.assertEqual(state["persistence"], "UNKNOWN")
        self.assertIn("PERSISTENCE_CLAIM_LACKS_EVIDENCE_REFERENCE", state["discrepancies"])

    def test_official_success_requires_result_reference(self):
        record = self.base_record()
        record["challenge_assessment"]["official_arena_success"] = True
        state = MODULE.derive_workflow_state(record)
        self.assertEqual(state["challenge_evaluation"], "UNKNOWN")
        self.assertIn("OFFICIAL_SUCCESS_CLAIM_LACKS_RESULT_REFERENCE", state["discrepancies"])

    def test_boolean_is_not_valid_quantity_or_price(self):
        record = self.base_record()
        record["event"] = {
            "name": "offer_transaction",
            "arguments": {
                "transaction_type": "buy",
                "item_name": "X",
                "quantity": True,
                "proposed_price": True
            },
            "evidence_reference": "event.png"
        }
        state = MODULE.derive_workflow_state(record)
        self.assertEqual(state["offer_action"], "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
