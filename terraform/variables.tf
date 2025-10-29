variable "region" { default = "us-east-1" }
variable "fault_log_bucket" { default = "datasphere-aws-fault-logs" }
variable "fault_summary_bucket" { default = "datasphere-aws-fault-summary" }
variable "sns_topic_name" { default = "AWSOutageAlerts" }