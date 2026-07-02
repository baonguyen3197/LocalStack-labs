import json
import uuid
import hashlib

from common.dynamodb import table


def lambda_handler(event, context):

    body = json.loads(event["body"])

    user = {
        "user_id": str(uuid.uuid4()),
        "username": body["username"],
        "password": hashlib.sha256(
            body["password"].encode()
        ).hexdigest()
    }

    table("users").put_item(
        Item=user
    )

    return {
        "statusCode": 201,
        "body": json.dumps({
            "user_id": user["user_id"]
        })
    }