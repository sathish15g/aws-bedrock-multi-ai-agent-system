import json
import boto3
import uuid
import os

# DynamoDB client
dynamodb_client = boto3.client('dynamodb')

# Table names from environment or defaults
AVAILABILITY_TABLE = os.environ.get('ROOM_AVAILABILITY_TABLE', 'room_availability')
BOOKING_TABLE = os.environ.get('ROOM_BOOKING_TABLE', 'room_booking')

def lambda_handler(event, context):
    """
    Lambda handler for booking a room.
    Expects event with requestBody containing booking details.
    """
    print(f"Received event: {event}")

    # Extract booking parameters from request body
    try:
        request_properties = event['requestBody']['content']['application/json']['properties']
    except KeyError:
        raise ValueError("Invalid event structure: missing requestBody")

    booking_params = {}
    for prop in request_properties:
        booking_params[prop['name']] = prop['value']

    required_params = ['guestName', 'checkInDate', 'numberofNights', 'roomType']
    for param in required_params:
        if param not in booking_params:
            raise ValueError(f"Missing required parameter: {param}")

    guest_name = booking_params['guestName']
    check_in_date = booking_params['checkInDate']
    num_nights = booking_params['numberofNights']
    room_type = booking_params['roomType']

    print(f"Booking request: {guest_name}, {check_in_date}, {num_nights} nights, {room_type}")

    # Check room availability
    try:
        availability_response = dynamodb_client.get_item(
            TableName=AVAILABILITY_TABLE,
            Key={'date': {'S': check_in_date}}
        )
    except Exception as e:
        print(f"Error checking availability: {e}")
        raise

    if 'Item' not in availability_response:
        return _create_error_response("No availability data found for the requested date")

    availability_data = availability_response['Item']
    garden_view_count = int(availability_data.get('gardenView', {}).get('S', '0'))
    sea_view_count = int(availability_data.get('seaView', {}).get('S', '0'))

    print(f"Current inventory - Garden View: {garden_view_count}, Sea View: {sea_view_count}")

    # Check if rooms are available
    if garden_view_count == 0 and sea_view_count == 0:
        return _create_error_response("No rooms available for the specified date")

    if room_type.lower() == 'garden view' and garden_view_count == 0:
        return _create_error_response("Garden View rooms not available for the specified date")
    elif room_type.lower() == 'sea view' and sea_view_count == 0:
        return _create_error_response("Sea View rooms not available for the specified date")

    # Generate booking ID and create booking record
    booking_id = str(uuid.uuid4())

    try:
        booking_response = dynamodb_client.put_item(
            TableName=BOOKING_TABLE,
            Item={
                'bookingId': {'S': booking_id},
                'checkInDate': {'S': check_in_date},
                'roomType': {'S': room_type},
                'guestName': {'S': guest_name},
                'numberofNights': {'S': num_nights}
            }
        )
    except Exception as e:
        print(f"Error creating booking: {e}")
        raise

    print(f"Booking created with ID: {booking_id}")

    # Update availability
    if room_type.lower() == 'garden view':
        new_count = str(garden_view_count - 1)
        update_expression = 'SET gardenView = :val'
    elif room_type.lower() == 'sea view':
        new_count = str(sea_view_count - 1)
        update_expression = 'SET seaView = :val'

    try:
        update_response = dynamodb_client.update_item(
            TableName=AVAILABILITY_TABLE,
            Key={'date': {'S': check_in_date}},
            UpdateExpression=update_expression,
            ExpressionAttributeValues={':val': {'S': new_count}}
        )
    except Exception as e:
        print(f"Error updating availability: {e}")
        raise

    print(f"Availability updated for {room_type} on {check_in_date}")

    # Prepare response for Bedrock Agent
    response_body = {
        'application/json': {
            'body': json.dumps({'bookingId': booking_id})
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

def _create_error_response(message):
    """Helper function to create error responses."""
    return {
        'statusCode': 404,
        'body': json.dumps({'error': message})
    }

