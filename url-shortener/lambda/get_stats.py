import json
import boto3
import os

dynamodb = boto3.resource('dynamodb')
TABLE_NAME = os.environ.get('TABLE_NAME', 'url-shortener-table')

def lambda_handler(event, context):
    try:
        short_code = event['pathParameters']['short_code']
        table = dynamodb.Table(TABLE_NAME)

        result = table.get_item(Key={'short_code': short_code})

        if 'Item' not in result:
            return response(404, {'error': 'Short URL not found'})

        item = result['Item']
        return response(200, {
            'short_code': item['short_code'],
            'long_url': item['long_url'],
            'created_at': item['created_at'],
            'click_count': int(item.get('click_count', 0))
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
