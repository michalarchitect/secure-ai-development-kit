import unittest
from document_access import DEMO_DOCUMENTS, document_preview, get_document


class DocumentAccessTests(unittest.TestCase):
    def test_owner_reads_body(self):
        self.assertEqual(get_document(DEMO_DOCUMENTS, "doc-1", "anna").body,
                         "Wtorek, godzina 10.00.")

    def test_owner_sees_title_only(self):
        self.assertEqual(document_preview(DEMO_DOCUMENTS, "doc-1", "anna"),
                         {"title": "Plan spotkania"})

    def test_other_user_cannot_read_or_preview(self):
        for operation in (get_document, document_preview):
            with self.subTest(operation=operation.__name__):
                with self.assertRaises(PermissionError):
                    operation(DEMO_DOCUMENTS, "doc-1", "piotr")

    def test_anonymous_cannot_read_or_preview(self):
        for user in (None, ""):
            for operation in (get_document, document_preview):
                with self.subTest(user=user, operation=operation.__name__):
                    with self.assertRaises(PermissionError):
                        operation(DEMO_DOCUMENTS, "doc-1", user)

    def test_missing_and_forbidden_have_same_error(self):
        for operation in (get_document, document_preview):
            messages = []
            for doc_id, user in (("missing", "anna"), ("doc-1", "piotr")):
                with self.assertRaises(PermissionError) as error:
                    operation(DEMO_DOCUMENTS, doc_id, user)
                messages.append(str(error.exception))
            self.assertEqual(messages[0], messages[1])

    def test_preview_does_not_modify_document(self):
        original = dict(DEMO_DOCUMENTS)
        document_preview(DEMO_DOCUMENTS, "doc-1", "anna")
        self.assertEqual(original, DEMO_DOCUMENTS)


if __name__ == "__main__":
    unittest.main()
