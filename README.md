# AWS Bedrock Multi-Agent Enterprise Travel System

A cutting-edge multi-agent orchestration platform built on Amazon Bedrock that demonstrates advanced AI agent collaboration for enterprise travel management. The system features a sophisticated Supervisor Agent that intelligently routes user requests between specialized collaborator agents, enabling seamless integration of HR leave management and hotel booking operations.

**Key Features:**
- **Intelligent Multi-Agent Orchestration**: Supervisor agent automatically routes requests based on user intent
- **Specialized Agent Collaboration**: Dedicated HR and Hotel agents handle domain-specific tasks
- **Enterprise-Grade Architecture**: Built on AWS Bedrock with robust IAM permissions and multi-agent collaboration
- **Comprehensive Demo Suite**: Visual demonstrations of agent routing and collaborative workflows

**Technology Stack:**
- Amazon Bedrock (Multi-Agent Collaboration)
- AWS Lambda & DynamoDB
- Streamlit UI for testing
- Python-based agent implementations

**Business Value:**
This project showcases how organizations can build scalable, intelligent agent systems that coordinate multiple AI assistants to provide unified, context-aware services across different business domains. The multi-agent approach enables complex workflow automation while maintaining specialized expertise in each functional area.

**Perfect for:** Enterprise AI implementations, multi-agent system demonstrations, AWS Bedrock advanced use cases, and AI orchestration pattern studies.

## 🤖 System Overview

This project implements a **Supervisor Agent** (Enterprise Travel Agent) that orchestrates between two specialized collaborator agents:

### HR Agent
- **Purpose**: Handles employee leave policy inquiries and leave balance checks
- **Location**: [HR Agent/](HR%20Agent/)
- **Setup**: Refer to [HR Agent README](HR%20Agent/README.md) for detailed implementation and configuration instructions

### Hotel Agent
- **Purpose**: Manages hotel room availability checking and booking operations
- **Location**: [Hotel Agent/](Hotel%20Agent/)
- **Setup**: Refer to [Hotel Agent README](Hotel%20Agent/README.md) for detailed implementation and configuration instructions

## 🏗️ Multi-Agent Architecture

The Supervisor Agent acts as an intelligent router that analyzes user intent and delegates tasks to the appropriate specialized agent.

![Enterprise Multi-Agent Architecture](images/Bedrock%20Enterprise%20Multi%20Agent.jpg)

## ⚙️ Supervisor Agent Configuration

### Step 1: Create Supervisor Agent
1. Navigate to AWS Bedrock Console
2. Create a new agent named "Enterprise Travel Agent"
3. Configure the following instructions:

```
You are an enterprise travel agent. You are supervisor agent and have 2 collaborator agents – HR
Agents and Hotel Booking Agents. The HR Agent can be used to answer questions about your leave
policy and get leave balance. The Hotel Booking Agent can be used to checking the hotel room
details, check the room availability for a particular date and book a hotel room based on user
provided details such as check in date, room type, guest name and number of nights.
```

![Create Enterprise Travel Agent](images/Enterprise%20travel%20agent.png)

### Step 2: Enable Multi-Agent Collaboration
Enable the multi-agent collaboration feature for the supervisor agent.

![Enable Multi-Agent Collaboration](images/enabling%20mullti%20collabrator.png)

### Step 3: Add Collaborator Agents
Configure the HR Agent and Hotel Agent as collaborators with appropriate permissions. Ensure the supervisor agent's IAM role has the `BedrockFullAccess` policy attached to enable multi-agent collaboration.

![Add Agent Permissions and Routing](images/Add%20permisssion%20Agent%20role%20and%20explains%20how%20%20routing%20happened%20to%20HR%20agent.png)

### Step 4: Configure Routing Logic
The supervisor agent automatically routes requests based on intent:
- **Leave-related queries** → Enterprise Agent (Supervisor Agent)
- **Booking-related queries** → Hotel Agent

![Supervisor Routing to Hotel Agent](images/Supervisor%20to%20Hotel%20Agent.png)

## 🎯 Demo and Testing

### Agent Interaction from UI
Experience the seamless collaboration between agents through the user interface.

![Enterprise Agent from UI](images/Enterprise%20agent%20from%20UI.png)


### Multi-Agent Routing Demo
Watch how the supervisor agent intelligently routes between HR and Hotel agents based on user queries.

![Final Multi-Agent Demo](images/Final%20demo%20-%20routed%20both%20to%20HR%20and%20Hotel.png)

## 📁 Project Structure

```
aws-bedrock-ai-agent-system/
├── images/                         # Multi-agent system architecture and demo images
├── supervisor agent instruction.txt # Supervisor agent configuration instructions
├── Hotel Agent/                    # Complete hotel management agent
│   ├── amazon-bedrock-agent-with-ui/
│   ├── example_action_group_room_availability/
│   ├── example_action_group_room_booking/
│   └── images/
├── HR Agent/                       # HR leave management agent
│   ├── example_action_group_leave_availability_check/
│   └── images/
└── README.md                       # This file (system overview)
```

## 📋 Prerequisites

- **AWS Account** with Amazon Bedrock access (Multi-Agent Collaboration enabled)
- **AWS CLI** configured
- **Python 3.x** for local testing
- **IAM permissions** for Bedrock agents, Lambda functions, and DynamoDB

## 🚀 Quick Start

1. **Set up individual agents** following their respective README instructions
2. **Configure the Supervisor Agent** using the steps above
3. **Test the multi-agent system** with various travel-related queries
4. **Verify routing** between HR and Hotel agents

## 🧪 Code Quality

All agent code has been validated for:
- ✅ Syntax correctness
- ✅ Import compatibility
- ✅ Lambda handler structure compliance

## 👨‍💻 Author

[Sathish G](https://www.linkedin.com/in/sathish15g/)

## 🤝 Contributing

Feel free to contribute by adding more specialized agents or improving the multi-agent orchestration logic.

## 📄 License

[License](LICENSE)
