import json
import boto3
from datetime import datetime

# Connect to DynamoDB
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('student')

def lambda_handler(event, context):
    try:
        body = json.loads(event["body"])

        name = body.get("name")
        email = body.get("email")
        phone = body.get("phone")
        message = body.get("message")

        if not email:
            return {
                "statusCode": 400,
                "body": json.dumps({"message": "Email is required"})
            }

        # Add timestamp
        created_at = datetime.utcnow().isoformat()

        table.put_item(
            Item={
                "email": email,
                "name": name,
                "phone": phone,
                "message": message,
                "created_at": created_at
            }
        )

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Data inserted successfully",
                "created_at": created_at
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }