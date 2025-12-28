# Bedrock AI Multi-Agent System for Hotel Management

A hands-on learning project demonstrating how to build AI agents using Amazon Bedrock, AWS Lambda, and DynamoDB for a hotel room availability and booking system.

## Author

[Sathish G](https://www.linkedin.com/in/sathish15g/)

Feel free to contact me if you need any help with the project or have questions about the implementation.

## Architecture Overview

The system consists of an AI agent built with Amazon Bedrock that can check room availability and book rooms. The agent interacts with two AWS Lambda functions via action groups, which in turn query and update DynamoDB tables.

![Architecture Diagram](images/Bedrock%20hotel%20management%20AI%20architecture.jpg)

## Project Structure

```
Hotel Agent/
├── amazon-bedrock-agent-with-ui/          # Streamlit UI for testing agents
│   ├── app.py                             # Main Streamlit application
│   ├── services/
│   │   └── bedrock_service.py            # Service for invoking Bedrock agents
│   ├── requirements.txt
│   ├── Dockerfile
│   └── README.md
├── example_action_group_room_availability/ # Example availability action group
│   ├── room_availability_handler.py       # Lambda function for checking availability
│   └── room_availability_schema.yaml      # OpenAPI schema
├── example_action_group_room_booking/     # Example booking action group
│   ├── room_booking_handler.py            # Lambda function for booking rooms
│   └── room_booking_schema.yaml           # OpenAPI schema
├── images/                                # Screenshots and diagrams
├── LICENSE
├── README.md                              # This file
└── Agent_Instructions.pdf
```

## Prerequisites

- AWS Account with access to Amazon Bedrock, Lambda, DynamoDB
- AWS CLI configured
- Python 3.x (for local testing if needed)
- IAM permissions for creating Bedrock agents, Lambda functions, DynamoDB tables

## Table Schemas

### Room Availability Table (`room_availability`)

- **Primary Key**: `date` (String)
- **Attributes**:
  - `gardenView` (String): Number of garden view rooms available
  - `seaView` (String): Number of sea view rooms available

Sample Item:
```json
{
  "date": {"S": "2023-12-25"},
  "gardenView": {"S": "5"},
  "seaView": {"S": "3"}
}
```

![Room Availability Schema](images/room%20availability%20schema.png)

### Room Booking Table (`room_booking`)

- **Primary Key**: `bookingId` (String)
- **Attributes**:
  - `checkInDate` (String): Check-in date
  - `roomType` (String): Type of room (e.g., "Garden View", "Sea View")
  - `guestName` (String): Name of the guest
  - `numberofNights` (String): Number of nights

Sample Item:
```json
{
  "bookingId": {"S": "123e4567-e89b-12d3-a456-426614174000"},
  "checkInDate": {"S": "2023-12-25"},
  "roomType": {"S": "Sea View"},
  "guestName": {"S": "Sathish"},
  "numberofNights": {"S": "2"}
}
```

![Booking Table Schema](images/booking%20table%20schema.png)

## Setup Instructions

Follow these steps to set up your own instance of the system. Refer to the provided images for visual guidance from the AWS console.

### 1. Enable Amazon Bedrock

- Go to AWS Bedrock console
- Enable model access for the required models (e.g., Titan, Claude)

![Model Access](images/model%20access.png)

### 2. Create DynamoDB Tables

#### Room Availability Table
- Create a table named `room_availability`
- Primary key: `date` (String)
- Add attributes: `gardenView` (String), `seaView` (String)
- Insert sample data for dates

![Room Availability Table](images/room%20availability%20table.png)

#### Room Booking Table
- Create a table named `room_booking`
- Primary key: `bookingId` (String)
- Add attributes: `checkInDate`, `roomType`, `guestName`, `numberofNights` (all String)

![Room Booking Table](images/room%20booking%20table.png)

### 3. Create Lambda Functions

#### Room Availability Lambda
- Create a Lambda function named `hotelRoomAvailablityInfo`
- Runtime: Python 3.x
- Copy code from `example_action_group_room_availability/room_availability_handler.py`
- Attach IAM role with DynamoDB read permissions
- Set environment variables:
  - `ROOM_AVAILABILITY_TABLE`: `room_availability`

![Room Availability Lambda](images/room%20availability%20lambda.png)

#### Room Booking Lambda
- Create a Lambda function named `hotelRoomBooking`
- Runtime: Python 3.x
- Copy code from `example_action_group_room_booking/room_booking_handler.py`
- Attach IAM role with DynamoDB read/write permissions
- Set environment variables:
  - `ROOM_AVAILABILITY_TABLE`: `room_availability`
  - `ROOM_BOOKING_TABLE`: `room_booking`

![Hotel Room Booking Lambda](images/hotel%20room%20booking%20lambda.png)

### 4. Create Bedrock Agent

- In Bedrock console, create a new agent
- Name: e.g., HotelManagementAgent
- Instructions: "You are a hotel management assistant that can check room availability and book rooms."

![Create Agent](images/create%20agent.png)

![Add Agent Name and Instructions](images/Add%20agnet%20name%20and%20agent%20instruction.png)

### 5. Add Action Groups

#### Availability Action Group
- Add action group for room availability
- Use OpenAPI schema from `example_action_group_room_availability/room_availability_schema.yaml`
- Link to the availability Lambda

![Agent Action Room Availability](images/Agent-action%20room%20availablity.png)

![Add OpenAPI Schema for Invoking](images/Add%20Open%20AI%20schema%20for%20invoking.png)

#### Booking Action Group
- Add action group for room booking
- Use OpenAPI schema from `example_action_group_room_booking/room_booking_schema.yaml`
- Link to the booking Lambda

![Add Agent Actions and Memory](images/add%20agent%20actions%20and%20memory.png)

### 6. Configure Permissions

- Grant Bedrock agent permissions to invoke Lambda functions

![Add Permission for Agent to Access Lambda](images/add%20permission%20for%20agent%20to%20access%20lambda.png)

- Configure DynamoDB permissions for Lambdas

![Configure Permission for DynamoDB](images/configure%20premission%20for%20dynamo%20db.png)

### 7. Configure Guardrails

To ensure safe and responsible AI interactions, configure guardrails for your agent to prevent harmful content.

- Create guardrails in the Bedrock console

![Create Guardrails](images/create%20guardrails.png)

- Review and create guardrails

![Review and Create Guardrails](images/review%20and%20create%20gaurdrails.png)

- Configure harmful categories to block

![Configure Harmful Categories](images/configure%20harmful%20categories.png)

- Attach guardrail to the hotel booking agent

![Attach Guardrail to Hotel Booking Agent](images/Attach%20guardrail%20to%20hotel%20booking%20agent.png)

- Test guardrails to ensure they work

![Test Guardrails](images/Test%20Guardrails.png)

### 8. Configure Short Term Memory

Enable short term memory for the agent to maintain context across conversations.

![Short Term Memory](images/short%20term%20memory.png)

### 9. Add Memory and Save

- Enable memory for the agent if needed
- Prepare and save the agent

![Save and Prepare](images/Save%20and%20prepare.png)

### 10. Test the Agent

- Use the Bedrock console to test queries like "Check room availability for 2023-12-25" or "Book a sea view room forSathishon 2023-12-25 for 2 nights"

![Room Availability Chat](images/Room%20availablity%20chat.png)

- Monitor logs in CloudWatch

![CloudWatch Logs for Tracing Issue](images/cloud%20watch%20logs%20for%20tracing%20issue.png)

## Testing with Streamlit UI

The project includes a generic Streamlit UI for testing Bedrock agents locally:

1. Navigate to `amazon-bedrock-agent-with-ui/`
2. Install dependencies: `pip install -r requirements.txt`
3. Set environment variables:
   - `BEDROCK_AGENT_ID`: Your agent ID
   - `BEDROCK_AGENT_ALIAS_ID`: Your agent alias ID
4. Run: `streamlit run app.py --server.port=8051 --server.address=localhost`

The UI provides:
- Chat interface for interacting with the agent
- Real-time trace visualization
- Citation display
- Session management

![Local UI Streamlit](images/Local%20UI%20streamlit.png)

## File Descriptions

- `README.md`: This file
- `LICENSE`: Project license
- `amazon-bedrock-agent-with-ui/`: Streamlit UI for testing Bedrock agents
  - `app.py`: Main Streamlit application with chat interface and trace visualization
  - `services/bedrock_service.py`: Service layer for invoking Bedrock agents
  - `requirements.txt`: Python dependencies
  - `Dockerfile`: Container configuration
- `example_action_group_room_availability/`: Example action group for checking room availability
  - `room_availability_handler.py`: Lambda function code with improved error handling, validation, and configurable table names
  - `room_availability_schema.yaml`: OpenAPI schema for the action group
- `example_action_group_room_booking/`: Example action group for booking rooms
  - `room_booking_handler.py`: Lambda function code with validation, inventory management, and configurable table names
  - `room_booking_schema.yaml`: OpenAPI schema for the action group
- `images/`: Screenshots and diagrams for setup guidance
- `Agent_Instructions.pdf`: [Additional instructions for agent setup](Hotel%20Agent%20Instruction.txt)
- `Taj-Fort-Aguada-Resort&Spa-Goa.pdf`: [Hotel brochure (sample)](Taj-Fort-Aguada-Resort&Spa-Goa.pdf)

## Usage

Once set up, users can interact with the Bedrock agent through the console or API to:
- Check room availability for specific dates
- Book rooms with guest details

## Demo

Here's a sample interaction with the Bedrock agent:

**User:** Check room availability for December 25, 2023

**Agent:** The room availability for December 25, 2023 is: Garden View: 5 rooms, Sea View: 3 rooms.

**User:** Book a Sea View room forSathishon December 25, 2023 for 2 nights

**Agent:** Your booking has been confirmed. Booking ID: 123e4567-e89b-12d3-a456-426614174000

![Demo Chat Interaction](images/Room%20availablity%20chat.png)

![Final Demo Testing and Trace ID](images/final%20demo%20testing%20&%20trace%20ID%20for%20debugging.png)

## Contributing

This is a learning project. Feel free to improve and share.

## 📄 License

[License](LICENSE)