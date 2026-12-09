import unittest
from policies import evaluate_policy


class TestABACPolicies(unittest.TestCase):

    def setUp(self):
        # User attributes
        self.user = {
            "user_id": "alice",
            "tenant_id": "company_A",
            "department": "Sales",
            "clearance": "internal",
            "active": True
        }

        # Resource attributes
        self.resource = {
            "table": "sales_data",
            "tenant_id": "company_A",
            "allowed_departments": ["Sales"],
            "allowed_actions": ["read"],
            "classification": "internal"
        }

        # Environment attributes
        self.environment = {
            "secure_connection": True,
            "location": "office"
        }

    def test_authorized_access(self):
        decision, reason = evaluate_policy(
            self.user, self.resource, "read", self.environment
        )
        self.assertEqual(decision, "ALLOW")

    def test_inactive_user_denied(self):
        self.user["active"] = False
        decision, reason = evaluate_policy(
            self.user, self.resource, "read", self.environment
        )
        self.assertEqual(decision, "DENY")

    def test_cross_tenant_access_denied(self):
        self.user["tenant_id"] = "company_B"
        decision, reason = evaluate_policy(
            self.user, self.resource, "read", self.environment
        )
        self.assertEqual(decision, "DENY")

    def test_wrong_department_denied(self):
        self.user["department"] = "Finance"
        decision, reason = evaluate_policy(
            self.user, self.resource, "read", self.environment
        )
        self.assertEqual(decision, "DENY")

    def test_insecure_connection_denied(self):
        self.environment["secure_connection"] = False
        decision, reason = evaluate_policy(
            self.user, self.resource, "read", self.environment
        )
        self.assertEqual(decision, "DENY")

    def test_unapproved_location_denied(self):
        self.environment["location"] = "home"
        decision, reason = evaluate_policy(
            self.user, self.resource, "read", self.environment
        )
        self.assertEqual(decision, "DENY")

    def test_invalid_action_denied(self):
        decision, reason = evaluate_policy(
            self.user, self.resource, "delete", self.environment
        )
        self.assertEqual(decision, "DENY")

    def test_insufficient_clearance_denied(self):
        self.user["clearance"] = "public"
        self.resource["classification"] = "confidential"

        decision, reason = evaluate_policy(
            self.user, self.resource, "read", self.environment
        )
        self.assertEqual(decision, "DENY")


if __name__ == "__main__":
    unittest.main(verbosity=2)