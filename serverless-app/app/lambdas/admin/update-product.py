import json

from common.dynamodb import table

def lambda_handler(event, context):
    product_id = event["pathParameters"]["product_id"]
    products = table("Products")
    current = products.get_item(Key={"product_id": product_id}).get("Item")

    item = current["Items"]

    body = json.loads(event["body"])

    item["name"] = body.get("name", item["name"])
    item["price"] = body.get("price", item["price"])

    products.put_item(Item=item)

    return {
        "statusCode": 200,
        "body": json.dumps(item)
    }