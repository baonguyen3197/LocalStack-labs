import json
import uuid

from common.dynamodb import table


def lambda_handler(event, context):

    body = json.loads(event["body"])

    order = {
        "order_id": str(uuid.uuid4()),
        "user_id": body["user_id"],
        "items": body["items"]
    }

    table("orders").put_item(
        Item=order
    )

    return {
        "statusCode": 201,
        "body": json.dumps(order)
    }