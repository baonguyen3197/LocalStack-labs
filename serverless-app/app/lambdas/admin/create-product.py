import json
import uuid

from common.dynamodb import table

def lambda_handler(event, context):
    body = json.loads(event["body"])

    product = {
        "product_id": str(uuid.uuid4()),
        "name": body["name"],
        "price": body["price"]
    }

    table("Products").put_item(Item=product)

    return {
        "statusCode": 201,
        "body": json.dumps(product)
    }