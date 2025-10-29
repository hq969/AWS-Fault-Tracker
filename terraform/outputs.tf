output "fault_log_bucket" { value = aws_s3_bucket.fault_logs.bucket }
output "sns_topic_arn" { value = aws_sns_topic.alerts.arn }