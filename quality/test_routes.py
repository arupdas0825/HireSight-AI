import sys
import unittest
from fastapi import FastAPI
from fastapi.testclient import TestClient

sys.path.insert(0, "server")
from app.api.routes import ats, analyze


class Routes(unittest.TestCase):
    def test_consistency(self):
        app = FastAPI()
        app.include_router(ats.router, prefix="/ats")
        app.include_router(analyze.router, prefix="/analyze")
        with TestClient(app) as client:
            data = dict(resume_text="SQL", job_description="Python SQL")
            result = client.post("/ats/", json=data).json()["data"]
            self.assertEqual(result["score"], 50)
            self.assertEqual(client.post("/analyze/", json=data).json()["data"]["ats"], result)
            data["resume_text"] = "a"*50001
            self.assertEqual(client.post("/ats/", json=data).status_code, 422)
