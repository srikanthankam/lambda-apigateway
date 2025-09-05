import json

def lambda_handler(event, context):
    name = event.get('name')

    if not name:
        params = event.get('queryStringParameters', {})
        name = params.get('name', 'World')
    return {
        'statusCode': 200,
        'body': f"Request Payload = {event}!"
    }
