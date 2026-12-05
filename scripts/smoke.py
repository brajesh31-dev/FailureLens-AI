"""Exercise four synthetic cases through the running FastAPI service."""

import argparse
import json
import time
from pathlib import Path
from urllib.request import Request, urlopen

BASE = "http://localhost:8000"


def request(route, payload=None):
    body = json.dumps(payload).encode() if payload is not None else None
    headers = {"Content-Type": "application/json"} if body else {}
    with urlopen(Request(BASE + route, data=body, headers=headers), timeout=10) as response:
        return json.load(response)


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--save", type=Path, help="save created run IDs for restart validation")
parser.add_argument("--verify", type=Path, help="read and verify earlier run IDs")
args = parser.parse_args()
assert request("/healthz") == {"status": "ok"}
if args.verify:
    for name, run_id in json.loads(args.verify.read_text()).items():
        route = f"/api/research/{run_id}"
        assert request(route)["state"] == "completed"
        assert request(f"{route}/report")["report"], name
        print(f"{name}: report persisted across restart")
    raise SystemExit(0)

runs = {}
for name, cik in [("WeWork", "1533523"), ("Bed Bath", "886158"),
                  ("Bird", "1577967"), ("Carvana", "1690820")]:
    result = request("/api/research", {"company_id": cik, "cik": cik, "use_replay": True})
    run_id = result["id"]
    route = f"/api/research/{run_id}"
    for _ in range(30):
        status = request(route)
        if status["state"] in {"completed", "completed_with_limits", "failed"}:
            break
        time.sleep(1)
    assert status["state"] == "completed", (name, status)
    for view in ("timeline", "financials", "outcome", "hypotheses", "report"):
        assert request(f"{route}/{view}"), (name, view)
    assert request(f"{route}/report")["report"], name
    runs[name] = run_id
    print(f"{name}: replay completed")

if args.save:
    args.save.write_text(json.dumps(runs))
