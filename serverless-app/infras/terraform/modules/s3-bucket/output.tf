output "bucket_id" {
  value = aws_s3_bucket.s3-bucket.id
}

output "bucket_arn" {
  value = aws_s3_bucket.s3-bucket.arn
}

output "bucket_name" {
  value = aws_s3_bucket.s3-bucket.bucket
}