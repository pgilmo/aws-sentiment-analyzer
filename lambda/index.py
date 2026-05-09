import json
import boto3
import urllib.parse
import os
import uuid
from datetime import datetime

s3_client = boto3.client('s3')
comprehend = boto3.client('comprehend')
dynamodb_resource = boto3.resource('dynamodb')

table_name = os.environ['TABLE_NAME']
table = dynamodb_resource.Table(table_name)

def lambda_handler(event, context):
    for record in event['Records']:
        bucket = record['s3']['bucket']['name']
        key = urllib.parse.unquote_plus(record['s3']['object']['key'])

        print(f'Processing file: s3://{bucket}/{key}')

        try:
            response = s3_client.get_object(Bucket=bucket, Key=key)
            content = response['Body'].read().decode('utf-8')

            sentiment_response = comprehend.detect_sentiment(
                Text = content,
                LanguageCode = 'en'
            )

            sentiment = sentiment_response['Sentiment']
            sentiment_score = sentiment_response['SentimentScore']

            item = {
                'id': str(uuid.uuid4()),
                'bucket': bucket,
                'key': key,
                'content': content[:200],
                'sentiment_score': sentiment_score,
                'timestamp': datetime.utcnow().isoformat()
            }

            table.put_item(Item=item)
            print(f"Successfully saved sentiment for {key}")

        except Exception as e:
            print(f'Error processing: {key}: {str(e)}')
            raise e
             
    return {
        'status_code': 200,
        'body': json.dumps('Processing completed')
    }