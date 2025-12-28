# Bedrock AI Agent for HR Leave Management

A hands-on learning project demonstrating how to build an AI agent using Amazon Bedrock for HR leave availability checking.

## Author

[Sathish G](https://www.linkedin.com/in/sathish15g/)

Feel free to contact me if you need any help with the project or have questions about the implementation.

## Architecture Overview

The system consists of an AI agent built with Amazon Bedrock that can check employee leave balances. The agent interacts with an AWS Lambda function via action groups, which queries a DynamoDB table.

![Architecture Diagram](images/HR%20Agent.png)

## Project Structure

```
HR Agent/
├── example_action_group_leave_availability_check/ # Example leave availability action group
│   ├── leave_availability_handler.py             # Lambda function for checking leave balance
│   └── leave_availability_schema.yaml            # OpenAPI schema
├── images/                                       # Screenshots and diagrams
└── README.md                                     # This file
```

## Prerequisites

- AWS Account with access to Amazon Bedrock, Lambda, DynamoDB
- AWS CLI configured
- Python 3.x (for local testing if needed)
- IAM permissions for creating Bedrock agents, Lambda functions, DynamoDB tables

## Table Schema

### Employee Leave Balance Table (`employee_leave_balance`)

- **Primary Key**: `empID` (String)
- **Attributes**:
  - `leaveBalance` (String): Number of leave days available
  - `employeeName` (String): Name of the employee

Sample Item:
```json
{
  "empID": {"S": "12345"},
  "leaveBalance": {"S": "15"},
  "employeeName": {"S": "Sathish"}
}
```

![Leave Table Schema](images/leave%20table%20dynamo%20db%20schema.png)

## Setup Instructions

For detailed setup instructions, including enabling Amazon Bedrock, creating DynamoDB tables, setting up Lambda functions, and configuring the Bedrock agent, please refer to the [Hotel Agent README](../Hotel%20Agent/README.md).

The implementation follows the same pattern as the Hotel Agent, with the action group handling leave balance queries instead of room availability.

## Demo

![HR Leave Demo](images/HR%20leave%20demo.png)

## 🤝 Contributing

Feel free to contribute by adding more specialized HR agent Logic

## 📄 License

[License](LICENSE)
