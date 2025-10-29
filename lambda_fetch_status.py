import boto3
import json
from datetime import datetime
import os

# Note: In AWS Lambda, avoid using requests without packaging it. Use builtin urllib if necessary or include requests in layer.
try:
    import requests
except Exception:
    requests = None

S3_BUCKET = os.getenv('FAULT_LOG_BUCKET', 'datasphere-aws-fault-logs')

def fetch_aws_status_rss():
    # fallback to urllib if requests not present
    url = "https://status.aws.amazon.com/rss/all.rss"
    if requests:
        r = requests.get(url, timeout=10)
        return r.text if r.status_code == 200 else None
    else:
        from urllib.request import urlopen
        with urlopen(url, timeout=10) as resp:
            return resp.read().decode('utf-8')

def lambda_handler(event, context):
    s3 = boto3.client('s3')
    raw = fetch_aws_status_rss()
    now = datetime.utcnow().strftime('%Y%m%d_%H%M%S')
    key = f'raw/aws_status_{now}.xml'
    if raw:
        s3.put_object(Bucket=S3_BUCKET, Key=key, Body=raw.encode('utf-8'), ContentType='application/rss+xml')
        return {'status':'ok', 's3_key': key}
    else:
        return {'status':'error', 'message':'failed to fetch status'}

if __name__ == '__main__':
    print(lambda_handler({}, type('C', (), {'aws_request_id':'local'}) ))