# AWSFaultTracker

Automated module to fetch, store, transform and visualize AWS service health / outage data.

Components:
- lambda_fetch_status.py : Lambda to fetch AWS RSS and store raw logs to S3
- glue_transform_job.py : Glue ETL job to aggregate and summarize outages
- streamlit_dashboard.py : Local dashboard to visualize summaries (for local/demo use)
- sns_alerts.py : Helper to publish alerts to SNS (or Slack via webhook)
- config.json : Example configuration for S3 bucket names, SNS topic ARNs
- terraform/ : Terraform skeleton to create S3, IAM, Lambda, SNS (example)

Notes:
- Running on AWS will incur costs. Audit IAM policies and enable KMS for production.
- Lambda code uses `requests`; include it in deployment package or use a Lambda layer.