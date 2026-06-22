import json
import boto3
import string
import random
import os
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
TABLE_NAME = os.environ.get('TABLE_NAME', 'url-shortener-table')
BASE_URL = os.environ.get('BASE_URL', 'https://your-api-id.execute-api.ap-south-1.amazonaws.com/prod')

def generate_short_code(length=6):
    """Generate a random 6-character short code."""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))

def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body', '{}'))
        long_url = body.get('long_url', '').strip()

        if not long_url:
            return response(400, {'error': 'long_url is required'})

        if not long_url.startswith(('http://', 'https://')):
            return response(400, {'error': 'URL must start with http:// or https://'})

        table = dynamodb.Table(TABLE_NAME)

        # Generate unique short code
        for _ in range(5):
            code = generate_short_code()
            existing = table.get_item(Key={'short_code': code})
            if 'Item' not in existing:
                break

        # Save to DynamoDB
        table.put_item(Item={
            'short_code': code,
            'long_url': long_url,
            'created_at': datetime.utcnow().isoformat(),
            'click_count': 0
        })

        short_url = f"{BASE_URL}/r/{code}"
        return response(200, {
            'short_url': short_url,
            'short_code': code,
            'long_url': long_url
        })

    except Exception as e:
        return response(500, {'error': str(e)})


def response(status_code, body):
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps(body)
    }
