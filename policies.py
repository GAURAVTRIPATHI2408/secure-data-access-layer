def evaluate_policy(user, resource, action, environment):
    """
    ABAC Policy Decision Point (PDP).
    Evaluates user, resource, action and environment attributes.
    Returns ALLOW or DENY with a reason.
    """

    # Rule 1: User must be active
    if user.get("active") is not True:
        return "DENY", "User account is inactive"

    # Rule 2: Tenant isolation
    if user.get("tenant_id") != resource.get("tenant_id"):
        return "DENY", "Cross-tenant access is prohibited"

    # Rule 3: Department access
    if user.get("department") not in resource.get(
        "allowed_departments", []
    ):
        return "DENY", "Department access not permitted"

    # Rule 4: Action permission
    if action not in resource.get("allowed_actions", []):
        return "DENY", "Requested action is not permitted"

    # Rule 5: Security clearance
    clearance_levels = {
        "public": 1,
        "internal": 2,
        "confidential": 3
    }

    user_level = clearance_levels.get(user.get("clearance"), 0)
    resource_level = clearance_levels.get(
        resource.get("classification"), 99
    )

    if user_level < resource_level:
        return "DENY", "Insufficient security clearance"

    # Rule 6: Secure connection
    if environment.get("secure_connection") is not True:
        return "DENY", "Secure connection required"

    # Rule 7: Approved location
    allowed_locations = ["office"]

    if environment.get("location") not in allowed_locations:
        return "DENY", "Access from this location is not permitted"

    return "ALLOW", "All ABAC policies passed"