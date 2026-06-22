# AWS Deployment Guide

## Step 1: Create DynamoDB Table

1. Go to **AWS Console → DynamoDB → Create Table**
2. Table name: `url-shortener-table`
3. Partition key: `short_code` (String)
4. Leave everything else as default → Click **Create**

---

## Step 2: Create IAM Role for Lambda

1. Go to **IAM → Roles → Create Role**
2. Trusted entity: **AWS Service → Lambda**
3. Attach these policies:
   - `AWSLambdaBasicExecutionRole`
   - `AmazonDynamoDBFullAccess`
4. Role name: `url-shortener-lambda-role`

---

## Step 3: Deploy Lambda Functions

Repeat these steps for each of the 3 Lambda functions:

### create_url Lambda
1. Go to **Lambda → Create Function**
2. Name: `url-shortener-create`
3. Runtime: **Python 3.12**
4. Execution role: `url-shortener-lambda-role`
5. Paste the code from `lambda/create_url.py`
6. Add Environment Variables:
   - `TABLE_NAME` = `url-shortener-table`
   - `BASE_URL` = *(fill after API Gateway step)*

### redirect_url Lambda
1. Name: `url-shortener-redirect`
2. Same runtime and role
3. Paste code from `lambda/redirect_url.py`
4. Add env var: `TABLE_NAME` = `url-shortener-table`

### get_stats Lambda
1. Name: `url-shortener-stats`
2. Same runtime and role
3. Paste code from `lambda/get_stats.py`
4. Add env var: `TABLE_NAME` = `url-shortener-table`

---

## Step 4: Create API Gateway

1. Go to **API Gateway → Create API → HTTP API**
2. Name: `url-shortener-api`
3. Add these routes:

| Method | Route | Lambda |
|--------|-------|--------|
| POST | `/shorten` | `url-shortener-create` |
| GET | `/r/{short_code}` | `url-shortener-redirect` |
| GET | `/stats/{short_code}` | `url-shortener-stats` |

4. Deploy the API to a stage named `prod`
5. Copy the **Invoke URL** (looks like `https://abc123.execute-api.ap-south-1.amazonaws.com/prod`)

---

## Step 5: Update BASE_URL

1. In each Lambda function → Environment Variables:
   - Set `BASE_URL` = your copied Invoke URL
2. In `index.html`:
   - Replace `const API_BASE = 'https://your-api-id...'` with your Invoke URL

---

## Step 6: Test

```bash
# Create a short URL
curl -X POST https://YOUR_API_URL/prod/shorten \
  -H "Content-Type: application/json" \
  -d '{"long_url": "https://github.com/ramkumar"}'

# Check stats
curl https://YOUR_API_URL/prod/stats/aB3xYz
```

Or open `index.html` in your browser and use the UI.
