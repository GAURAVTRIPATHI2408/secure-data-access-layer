import json
from policies import evaluate_policy
from audit import log_access

DATA_FILE = "data/sample_data.json"


def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Validate required data structure
        if not isinstance(data, dict):
            raise ValueError("JSON root must be an object")

        if not isinstance(data.get("users"), list):
            raise ValueError("Users data must be a list")

        if not isinstance(data.get("tables"), list):
            raise ValueError("Tables data must be a list")

        return data

    except FileNotFoundError:
        print("[ERROR] Sample data file not found.")
    except json.JSONDecodeError:
        print("[ERROR] Sample data contains invalid JSON.")
    except (ValueError, TypeError) as error:
        print(f"[ERROR] Invalid data structure: {error}")
    
    return None


def access_data(user_id, table_name, action="read"):

    environment = {
        "secure_connection": True,
        "location": "office"
    }

    # Load and validate data
    data = load_data()

    if data is None:
        print("[ERROR] Unable to process access request.")
        return None

    # Find requested user
    user = next(
        (u for u in data["users"]
         if isinstance(u, dict) and u.get("user_id") == user_id),
        None
    )

    if user is None:
        log_access(
            None, None, action, environment,
            "DENY", "User not found"
        )
        print("[DENY] User not found")
        return None

    # Find requested resource
    resource = next(
        (t for t in data["tables"]
         if isinstance(t, dict) and t.get("table") == table_name),
        None
    )

    if resource is None:
        log_access(
            user, None, action, environment,
            "DENY", "Table not found"
        )
        print("[DENY] Table not found")
        return None

    # Evaluate ABAC policy
    decision, reason = evaluate_policy(
        user, resource, action, environment
    )

    # Record access decision
    log_access(
        user, resource, action,
        environment, decision, reason
    )

    # Grant data only when policy allows access
    if decision == "ALLOW":
        print("\nACCESS GRANTED")
        print("User:", user_id)
        print("Table:", table_name)
        print("Data:")

        rows = resource.get("rows", [])

        for row in rows:
            print(row)

        return rows

    print("\nACCESS DENIED")
    print("Reason:", reason)

    return None