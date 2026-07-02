import json

from common.dynamodb import table


def lambda_handler(event, context):

    product_id = event["pathParameters"]["id"]

    result = table("products").get_item(
        Key={
            "product_id": product_id
        }
    )

    return {
        "statusCode": 200,
        "body": json.dumps(
            result.get("Item")
        )
    }