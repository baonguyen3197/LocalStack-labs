module "s3_bucket" {
  source = "./modules/s3-bucket"

  bucket_name = "serverless-app-bucket"
  environment = "dev"
}