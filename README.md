# Secure Data Access Layer with Attribute-Based Access Control (ABAC)

## Project Overview

This project implements a Secure Data Access Layer using Attribute-Based Access Control (ABAC) to protect sensitive data tables.

The system evaluates access requests based on user attributes, resource attributes, requested actions, and environmental conditions.

It uses a Policy Decision Point (PDP) to make access decisions and maintains audit logs for security monitoring and accountability.

## Objectives

- Implement an Attribute-Based Access Control (ABAC) model.
- Evaluate access requests using user, resource, action, and environment attributes.
- Enforce secure data access through a Policy Decision Point (PDP).
- Simulate multiple user personas.
- Maintain audit logs for ALLOW and DENY decisions.
- Provide a command-line interface for testing access requests.

## Key Features

- **Attribute-Based Access Control:** Access decisions depend on multiple attributes.
- **Policy Decision Point (PDP):** Evaluates policies and returns ALLOW or DENY.
- **Tenant Isolation:** Prevents unauthorized cross-tenant access.
- **Department-Based Access:** Restricts access based on department attributes.
- **Security Clearance:** Checks whether users have sufficient clearance.
- **Environment Security:** Requires a secure connection and approved location.
- **Audit Logging:** Records access decisions with timestamps and context.
- **Error Handling:** Handles missing files, invalid JSON, and invalid data structures.
- **Unit Testing:** Includes automated tests for policy validation.

## ABAC Policy Attributes

| Attribute Type | Examples |
|---|---|
| User | User ID, department, tenant ID, active status, clearance |
| Resource | Table name, classification, tenant ID, allowed departments |
| Action | Read, write, delete |
| Environment | Secure connection, location |

## Project Structure

```text
secure-data-access-layer/
│
├── data/
│   └── sample_data.json
│
├── logs/
│
├── tests/
│   └── test_policies.py
│
├── main.py
├── policies.py
├── data_access.py
├── audit.py
├── README.md
└── .gitignore
```

## Technologies Used

- Python 3
- JSON
- Git
- GitHub
- Visual Studio Code
- Python Unittest Framework

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd secure-data-access-layer
```

### 3. Run the Application

```bash
python main.py
```

## Running Automated Tests

Run the following command from the project root directory:

```bash
python -m unittest discover -s tests -v
```

The project includes 8 automated policy tests.

## Sample Access Scenarios

| User | Requested Table | Expected Decision |
|---|---|---|
| Alice | sales_data | ALLOW |
| Bob | sales_data | DENY |
| Charlie | analytics_data | ALLOW |
| Charlie | sales_data | DENY |

## Audit Logging

Every evaluated access request is recorded in:

```text
logs/access_audit.jsonl
```

Audit records contain:

- Timestamp
- User ID
- Tenant ID
- Department
- Requested resource
- Action
- Environment
- Access decision
- Reason for the decision

## Security Policies

The system enforces the following policies:

1. Only active users can access resources.
2. Users cannot access resources belonging to another tenant.
3. Department attributes must satisfy resource access requirements.
4. Requested actions must be permitted.
5. User security clearance must meet the resource classification.
6. Access requires a secure connection.
7. Access is restricted to approved locations.

## Expected Output

**Authorized Request:**

```text
ACCESS GRANTED
```

**Unauthorized Request:**

```text
ACCESS DENIED
```

## Learning Outcomes

- Understanding Attribute-Based Access Control.
- Implementing a Policy Decision Point.
- Applying fine-grained access control.
- Working with JSON-based data.
- Implementing audit logging.
- Writing automated unit tests.
- Using Git and GitHub for version control.

## Future Improvements

- Add a web-based dashboard.
- Store policies in an external configuration system.
- Integrate database connectivity.
- Add authentication and user management.
- Expand automated integration testing.

## Conclusion

This project demonstrates a Python-based Secure Data Access Layer using Attribute-Based Access Control. It provides fine-grained access decisions, tenant isolation, security checks, and audit logging to support secure data management.

---

**Project:** Secure Data Access Layer with Attribute-Based Access Controls  
**Language:** Python 3  
**Version:** 1.0