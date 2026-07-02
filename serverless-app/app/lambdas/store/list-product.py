import json

from common.dynamodb import table


def lambda_handler(event, context):

    result = table("products").scan()

    return {
        "statusCode": 200,
        "body": json.dumps(
            result.get("Items", [])
        )
    }