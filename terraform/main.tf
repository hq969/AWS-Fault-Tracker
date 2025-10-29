# Terraform skeleton to create S3 buckets, SNS topic, and IAM role for Lambda
terraform {
  required_providers {
    aws = { source = "hashicorp/aws" }
  }
}
provider "aws" { region = var.region }

resource "aws_s3_bucket" "fault_logs" {
  bucket = var.fault_log_bucket
  acl    = "private"
}

resource "aws_s3_bucket" "fault_summary" {
  bucket = var.fault_summary_bucket
  acl    = "private"
}

resource "aws_sns_topic" "alerts" {
  name = var.sns_topic_name
}

resource "aws_iam_role" "lambda_role" {
  name = "datasphere_fault_lambda_role"
  assume_role_policy = data.aws_iam_policy_document.lambda_assume.json
}

data "aws_iam_policy_document" "lambda_assume" {
  statement {
    actions = ["sts:AssumeRole"]
    principals {
      type = "Service"
      identifiers = ["lambda.amazonaws.com"]
    }
  }
}