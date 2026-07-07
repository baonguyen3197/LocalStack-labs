# Make bucket for terraform state
awslocal s3 mb s3://tfstate-bucket

# Verify bucket creation
awslocal s3 ls