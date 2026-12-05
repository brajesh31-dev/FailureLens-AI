"""Exercise four synthetic cases through the running FastAPI service."""

import json
import time
from urllib.request import Request, urlopen

BASE = "http://localhost:8000"


def request(route, payload=None):
    body = json.dumps(payload).encode() if payload is not None else None
    headers = {"Content-Type": "application/json"} if body else {}
    with urlopen(Request(BASE + route, data=body, headers=headers), timeout=10) as response:
        return json.load(response)


assert request("/healthz") == {"status": "ok"}
for name, cik in [("WeWork", "1533523"), ("Bed Bath", "886158"),
                  ("Bird", "1577967"), ("Carvana", "1690820")]:
    result = request("/api/research", {"company_id": cik, "cik": cik, "use_replay": True})
    route = "/api/research/" + (result.get("run_id") or result["id"])
    for _ in range(30):
        status = request(route)
        if status["state"] in {"complete", "completed", "failed"}:
            break
        time.sleep(1)
    assert status["state"] in {"complete", "completed"}, (name, status)
    for view in ("timeline", "financials", "outcome", "hypotheses", "report"):
        assert request(f"{route}/{view}"), (name, view)
    print(f"{name}: replay completed")
