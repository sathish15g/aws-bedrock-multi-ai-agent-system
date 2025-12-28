# Agents for Amazon Bedrock Test UI

A generic Streamlit UI for testing generative AI agents built using Agents for Amazon Bedrock. For more information, refer to the blog post [Developing a Generic Streamlit UI to Test Amazon Bedrock Agents](https://blog.avangards.io/developing-a-generic-streamlit-ui-to-test-amazon-bedrock-agents).

![Bedrock Hotel Management AI Architecture](../images/Bedrock%20hotel%20management%20AI%20architecture.jpg)

## Project Structure

```
amazon-bedrock-agent-with-ui/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Docker configuration
├── logging.yaml.template          # Logging configuration template
├── services/
│   └── bedrock_service.py         # Service for invoking Bedrock agents
└── README.md                       # This file
```

## Example Action Groups

The repository includes example action groups demonstrating how to integrate Bedrock agents with AWS Lambda and DynamoDB:

- `../example_action_group_room_availability/` - Example for checking room availability
- `../example_action_group_room_booking/` - Example for booking rooms

These examples show how to:
- Create Lambda functions for agent actions
- Define OpenAPI schemas for action groups
- Handle DynamoDB operations
- Configure environment variables for table names

# Prerequisites

- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
- [Python 3](https://www.python.org/downloads/)

# Running Locally

1. Run the following `pip` command to install the dependencies:

   ```
   pip install -r requirements.txt
   ```

2. Set the following environment variables either directly or using a `.env` file (use `.env.template` as a starting point):
   - `BEDROCK_AGENT_ID` - The ID of the agent.
   - `BEDROCK_AGENT_ALIAS_ID` - The ID of the agent alias.
   - The [AWS environment variables](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.html) that provides the credentials to your account. The principal must have the necessary permissions to invoke the Bedrock agent.
3. (Optional) Set the following environment variables similarly to customize the UI:
   - `BEDROCK_AGENT_TEST_UI_TITLE` - The page title. The default `Agents for Amazon Bedrock Test UI` will used if it is not set.
   - `BEDROCK_AGENT_TEST_UI_ICON` - The favicon, such as `:bar_chart:`. The default Streamlit icon will be used if it is not set.
4. (Optional) Set the `LOG_LEVEL` environment variable for additional logging using a standard format. If more advanced configuration is needed, copy `logging.yaml.template` and `logging.yaml` and configure it as appropriate.
5. Run the following command to start the Streamlit app:

   ```
   streamlit run app.py --server.port=8051 --server.address=localhost
   ```

![Local UI Streamlit](../images/Local%20UI%20streamlit.png)
