import unittest
from rag import cosine, grounded_prompt, select_sources


class RagTests(unittest.TestCase):
    def test_cosine_orthogonal_vectors(self):
        self.assertEqual(cosine([1.0, 0.0], [0.0, 1.0]), 0.0)

    def test_prompt_contains_question_and_source(self):
        prompt = grounded_prompt("请假?", [{"source": "制度.txt", "text": "请提前申请"}])
        self.assertIn("请假?", prompt)
        self.assertIn("制度.txt", prompt)

    def test_low_relevance_does_not_produce_sources(self):
        self.assertEqual(select_sources([(0.1, "无关")], "a.txt", threshold=0.5), [])

    def test_sources_include_score_and_original_text(self):
        result = select_sources([(0.8, "原文")], "a.txt", threshold=0.5)
        self.assertEqual(result[0]["text"], "原文")
        self.assertEqual(result[0]["score"], 0.8)
