import json
import os
from datetime import datetime, timezone

LOG_FILE = os.path.join("logs", "access_audit.jsonl")


def log_access(user, resource, action, environment, decision, reason):
    os.makedirs("logs", exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user_id": user.get("user_id"),
        "tenant_id": user.get("tenant_id"),
        "department": user.get("department"),
        "resource": resource.get("table"),
        "action": action,
        "environment": environment,
        "decision": decision,
        "reason": reason
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")

    print(f"[AUDIT] {decision}: {reason}")