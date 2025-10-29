import boto3
import os

SNS_TOPIC_ARN = os.getenv('SNS_TOPIC_ARN', None)
SLACK_WEBHOOK = os.getenv('SLACK_WEBHOOK', None)

def publish_sns(subject, message):
    if not SNS_TOPIC_ARN:
        print('SNS_TOPIC_ARN not set; skipping SNS publish')
        return
    sns = boto3.client('sns')
    sns.publish(TopicArn=SNS_TOPIC_ARN, Subject=subject, Message=message)

def post_slack(message):
    if not SLACK_WEBHOOK:
        print('SLACK_WEBHOOK not set; skipping Slack post')
        return
    try:
        import requests
        requests.post(SLACK_WEBHOOK, json={'text': message}, timeout=5)
    except Exception as e:
        print('Slack post failed', e)