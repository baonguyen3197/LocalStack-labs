import json
import hashlib

from common.dynamodb import table


def lambda_handler(event, context):

    body = json.loads(event["body"])

    result = table("users").get_item(
        Key={
            "user_id": body["user_id"]
        }
    )

    user = result.get("Item")

    if not user:
        return {
            "statusCode": 404
        }

    password = hashlib.sha256(
        body["password"].encode()
    ).hexdigest()

    if password != user["password"]:
        return {
            "statusCode": 401
        }

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "login success"
        })
    }