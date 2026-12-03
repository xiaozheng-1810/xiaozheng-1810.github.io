import unittest
from fastapi.testclient import TestClient
from app import app, kb


class ApiTests(unittest.TestCase):
    def setUp(self):
        kb._documents.clear()
        self.client = TestClient(app)

    def test_upload_and_answer_include_source(self):
        response = self.client.post("/documents", files={"file": ("leave.txt", "请假需要提前三天申请。".encode(), "text/plain")})
        self.assertEqual(response.status_code, 201)
        response = self.client.post("/ask", json={"question": "请假需要提前申请吗"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["sources"][0]["source"], "leave.txt")

    def test_no_evidence_returns_explicit_message(self):
        response = self.client.post("/ask", json={"question": "天气怎么样"})
        self.assertEqual(response.json()["sources"], [])
        self.assertIn("没有找到", response.json()["answer"])

    def test_non_text_file_is_rejected(self):
        response = self.client.post("/documents", files={"file": ("a.pdf", b"binary", "application/pdf")})
        self.assertEqual(response.status_code, 400)

    def test_vue_page_is_available(self):
        response = self.client.get("/vue")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Vue 知识库", response.text)
