import unittest
from ledger import validate_ledger


class LedgerTests(unittest.TestCase):
    def setup_ledger(self):
        return {
            "sources": [{"id": "s", "title": "Synthetic source"}],
            "claims": [{"id": "c", "text": "Synthetic claim", "status": "draft",
                        "references": [{"source_id": "s", "locator": "p. 2"}]}]
        }

    def test_draft_valid_but_not_reviewed(self):
        document = self.setup_ledger()
        self.assertEqual(validate_ledger(document), [])
        self.assertTrue(validate_ledger(document, require_review=True))

    def test_invalid_reference(self):
        document = self.setup_ledger()
        document["claims"][0]["references"][0]["source_id"] = "unknown"
        self.assertTrue(validate_ledger(document))

    def test_review_requires_a_note_and_reference(self):
        document = self.setup_ledger()
        document["claims"][0]["status"] = "reviewed"
        self.assertTrue(validate_ledger(document))
        document["claims"][0]["reviewer_note"] = "Checked the source passage."
        self.assertEqual(validate_ledger(document, require_review=True), [])
        document["claims"][0]["references"] = []
        self.assertTrue(validate_ledger(document))

    def test_duplicate_id_and_credential_url(self):
        document = self.setup_ledger()
        document["sources"].append({"id": "s", "title": "Duplicate"})
        self.assertTrue(validate_ledger(document))
        document = self.setup_ledger()
        document["sources"][0]["url"] = "https://user:pass@example.invalid/"
        self.assertTrue(validate_ledger(document))

    def test_malformed_records_are_reported_not_crashes(self):
        self.assertTrue(validate_ledger({"sources":[{}], "claims":[None]}))
        self.assertTrue(validate_ledger([]))
