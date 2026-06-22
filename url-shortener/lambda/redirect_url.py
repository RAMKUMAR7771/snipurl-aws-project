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
            return {
                'statusCode': 404,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({'error': 'Short URL not found'})
            }

        item = result['Item']

        # Increment click count
        table.update_item(
            Key={'short_code': short_code},
            UpdateExpression='SET click_count = click_count + :val',
            ExpressionAttributeValues={':val': 1}
        )

        # Redirect to original URL
        return {
            'statusCode': 301,
            'headers': {
                'Location': item['long_url'],
                'Access-Control-Allow-Origin': '*'
            },
            'body': ''
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'error': str(e)})
        }
