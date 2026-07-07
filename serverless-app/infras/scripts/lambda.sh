# Create a Lambda function using the AWS CLI and LocalStack
awslocal lambda create-function \
    --function-name localstack-lambda-url-example \
    --runtime nodejs22.x \
    --zip-file fileb://../../src/function.zip \
    --handler index.handler \
    --role arn:aws:iam::000000000000:role/lambda-role

# Delete the Lambda function
awslocal lambda delete-function \
  --function-name localstack-lambda-url-example
  
# Verify the Lambda function creation
awslocal lambda list-functions

# Create a Lambda function URL
awslocal lambda create-function-url-config \
    --function-name localstack-lambda-url-example \
    --auth-type NONE

# Delete the Lambda function URL
awslocal lambda delete-function-url-config \
  --function-name localstack-lambda-url-example

# Test the Lambda function URL
curl -X POST \
    'http://dvzb3fxo0g8r8wvbumqgmg7f5b5nirbj.lambda-url.us-west-2.localhost.localstack.cloud:4566/' \
    -H 'Content-Type: application/json' \
    -d '{"num1": "10", "num2": "10"}'