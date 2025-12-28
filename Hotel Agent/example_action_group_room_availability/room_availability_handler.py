import json
import boto3
import os

# DynamoDB client
dynamodb_client = boto3.client('dynamodb')

# Table name from environment or default
TABLE_NAME = os.environ.get('ROOM_AVAILABILITY_TABLE', 'room_availability')

def lambda_handler(event, context):
    """
    Lambda handler for checking room availability.
    Expects event with parameters containing the date.
    """
    print(f"Received event: {event}")

    # Extract the date parameter
    if not event.get('parameters') or len(event['parameters']) == 0:
        raise ValueError("Missing required parameter: date")

    requested_date = event['parameters'][0]['value']
    print(f"Checking availability for date: {requested_date}")

    # Query DynamoDB for room availability
    try:
        response = dynamodb_client.get_item(
            TableName=TABLE_NAME,
            Key={'date': {'S': requested_date}}
        )
    except Exception as e:
        print(f"Error querying DynamoDB: {e}")
        raise

    if 'Item' not in response:
        availability_data = {"message": "No availability data found for the requested date"}
    else:
        availability_data = response['Item']
        print(f"Retrieved availability data: {availability_data}")

    # Prepare response for Bedrock Agent
    response_body = {
        'application/json': {
            'body': json.dumps(availability_data)
        }
    }

    action_response = {
        'actionGroup': event['actionGroup'],
        'apiPath': event['apiPath'],
        'httpMethod': event['httpMethod'],
        'httpStatusCode': 200,
        'responseBody': response_body
    }

    api_response = {
        'messageVersion': '1.0',
        'response': action_response,
        'sessionAttributes': event.get('sessionAttributes', {}),
        'promptSessionAttributes': event.get('promptSessionAttributes', {})
    }

    print(f"Returning response: {api_response}")
    return api_response