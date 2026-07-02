from common.dynamodb import table


def lambda_handler(event, context):

    product_id = event["pathParameters"]["id"]

    table("products").delete_item(
        Key={
            "product_id": product_id
        }
    )

    return {
        "statusCode": 204
    }