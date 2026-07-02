import boto3
import os

dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url=os.getenv("DynamodbEndpointUrl", None)
)

def table(table_name):
    return dynamodb.Table(table_name)