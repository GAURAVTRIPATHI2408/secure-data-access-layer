import json
import os
from datetime import datetime, timezone

LOG_FILE = os.path.join("logs", "access_audit.jsonl")


def log_access(user, resource, action, environment, decision, reason):

    os.makedirs("logs", exist_ok=True)

    # Handle missing user or resource safely
    user = user or {}
    resource = resource or {}
    environment = environment or {}

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user_id": user.get("user_id", "unknown"),
        "tenant_id": user.get("tenant_id", "unknown"),
        "department": user.get("department", "unknown"),
        "resource": resource.get("table", "unknown"),
        "action": action,
        "environment": environment,
        "decision": decision,
        "reason": reason
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")

    print(f"[AUDIT] {decision}: {reason}")