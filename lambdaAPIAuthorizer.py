import json

def generate_api_resource_policy(principal_id, effect, resource):
    auth_response = {}
    auth_response['principalId'] = principal_id
    if effect and resource:
        policy_document = {
            'Version': '2012-10-17',
            'Statement': [{
                'Action': 'execute-api:Invoke',
                'Effect': effect,
                'Resource': resource
            }]
        }
        auth_response['policyDocument'] = policy_document
    return auth_response

def lambda_handler(event, context):
    token = event['authorizationToken']
    valid_token = "a9f3b1d0e47a4c88b9f7d02e6c84f6af.8a1d5f91b2c34e7ea8a4f90c56e9d713"

    if token == valid_token:
        return generate_api_resource_policy("user", "Allow", event["methodArn"])
    else:
        return generate_api_resource_policy("user", "Deny", event["methodArn"])
