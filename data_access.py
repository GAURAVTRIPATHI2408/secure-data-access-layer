import json
from policies import evaluate_policy
from audit import log_access


DATA_FILE = "data/sample_data.json"


def load_data():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def access_data(user_id, table_name, action="read"):
    data = load_data()

    # Find requested user
    user = next(
        (u for u in data["users"] if u["user_id"] == user_id),
        None
    )

    if user is None:
        print("[DENY] User not found")
        return None

    # Find requested table
    resource = next(
        (t for t in data["tables"] if t["table"] == table_name),
        None
    )

    if resource is None:
        print("[DENY] Table not found")
        return None

    # Environment attributes
    environment = {
        "secure_connection": True,
        "location": "office"
    }

    # Ask PDP for permission
    decision, reason = evaluate_policy(
        user, resource, action, environment
    )

    # Record the decision
    log_access(
        user, resource, action,
        environment, decision, reason
    )

    # Return data only when access is allowed
    if decision == "ALLOW":
        print("\nACCESS GRANTED")
        print("User:", user_id)
        print("Table:", table_name)
        print("Data:")

        for row in resource["rows"]:
            print(row)

        return resource["rows"]

    print("\nACCESS DENIED")
    print("Reason:", reason)

    return None