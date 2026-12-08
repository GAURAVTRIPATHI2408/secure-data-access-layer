# Secure Data Access Layer with Attribute-Based Access Control (ABAC)

## Project Overview
This project implements a secure data access layer using Attribute-Based Access Control (ABAC) in Python.

It controls access to sensitive data based on user attributes, resource attributes, requested actions, and environment conditions.

## Key Features
- Attribute-Based Access Control (ABAC)
- Multi-tenant data isolation
- Department-based access control
- Security clearance validation
- Secure connection validation
- Access decision logging
- Access granted and denied responses

## Technologies Used
- Python 3
- JSON
- Git
- GitHub
- Visual Studio Code

## Project Structure
```text
secure_data_access_layer/
├── data/
│   └── sample_data.json
├── logs/
├── main.py
├── policies.py
├── data_access.py
├── audit.py
└── README.md
```

## How to Run

1. Clone the repository:
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:
```bash
cd secure-data-access-layer
```

3. Run the application:
```bash
python main.py
```

## Access Control Rules
- User account must be active.
- User and resource must belong to the same tenant.
- Department must be authorized.
- Requested action must be permitted.
- User must have sufficient security clearance.
- Secure connection must be enabled.

## Audit Logging
The application records access decisions, timestamps, user information, requested actions, and reasons in an audit log.

## Project Objective
To demonstrate secure data access using attribute-based policies, tenant isolation, and audit logging.

## Author
Gaurav Tripathi

## Disclaimer
This is an educational project demonstrating ABAC concepts. It is not intended as a production-ready security system.