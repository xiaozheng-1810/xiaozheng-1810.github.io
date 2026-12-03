import unittest
from kb import KnowledgeBase


class KnowledgeBaseTests(unittest.TestCase):
    def test_add_and_search_returns_original_source(self):
        kb = KnowledgeBase()
        kb.add("请假制度.txt", "员工请假需要提前三天申请。")
        result = kb.search("请假需要提前申请吗")
        self.assertTrue(result)
        self.assertEqual(result[0]["source"], "请假制度.txt")
        self.assertIn("三天", result[0]["text"])

    def test_unrelated_question_has_no_evidence(self):
        kb = KnowledgeBase()
        kb.add("制度.txt", "差旅报销需要发票。")
        self.assertEqual(kb.search("今天的天气怎么样"), [])

    def test_empty_documents_are_rejected(self):
        kb = KnowledgeBase()
        with self.assertRaises(ValueError):
            kb.add("空.txt", "  ")

    def test_single_character_question_can_find_text(self):
        kb = KnowledgeBase()
        kb.add("制度.txt", "员工请假应提前申请。")
        self.assertTrue(kb.search("假"))

    def test_word_crossing_chunk_boundary_can_be_found(self):
        kb = KnowledgeBase()
        kb.add("制度.txt", "甲" * 399 + "请假")
        self.assertTrue(kb.search("请假"))


if __name__ == "__main__":
    unittest.main()
