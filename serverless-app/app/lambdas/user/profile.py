import json

from common.dynamodb import table


def lambda_handler(event, context):

    user_id = event["pathParameters"]["id"]

    result = table("users").get_item(
        Key={
            "user_id": user_id
        }
    )

    return {
        "statusCode": 200,
        "body": json.dumps(
            result.get("Item")
        )
    }