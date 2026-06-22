# ⚡ SnipURL – Serverless URL Shortener on AWS

A fully serverless URL shortener built with **AWS Lambda**, **DynamoDB**, and **API Gateway**. Shorten any URL, track click counts, and redirect users — all without managing any servers.

![AWS](https://img.shields.io/badge/AWS-Lambda-orange?logo=amazonaws)
![AWS](https://img.shields.io/badge/AWS-DynamoDB-blue?logo=amazonaws)
![AWS](https://img.shields.io/badge/AWS-API%20Gateway-purple?logo=amazonaws)
![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)

---

## 🏗️ Architecture

```
User → API Gateway → Lambda (create_url)   → DynamoDB (store)
User → API Gateway → Lambda (redirect_url) → DynamoDB (lookup) → 301 Redirect
User → API Gateway → Lambda (get_stats)    → DynamoDB (lookup) → JSON stats
```

## ✨ Features

- 🔗 Shorten any long URL to a 6-character code
- 🔄 Auto-redirect to original URL via short link
- 📊 Track click count per short URL
- 🌐 Simple web UI (no framework, plain HTML/CSS/JS)
- ☁️ 100% serverless — no EC2, no servers to manage

## 📁 Project Structure

```
url-shortener/
├── lambda/
│   ├── create_url.py       # POST /shorten → creates short URL
│   ├── redirect_url.py     # GET /r/{code} → redirects to original
│   └── get_stats.py        # GET /stats/{code} → returns click stats
├── index.html              # Frontend UI
├── docs/
│   └── DEPLOYMENT.md       # Step-by-step AWS setup guide
└── README.md
```

## 🚀 Quick Start

See [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) for the full step-by-step AWS setup.

**Summary:**
1. Create a **DynamoDB** table: `url-shortener-table` (partition key: `short_code`)
2. Create an **IAM role** for Lambda with DynamoDB access
3. Deploy 3 **Lambda functions** (Python 3.12) with the code from `/lambda`
4. Create an **API Gateway HTTP API** with 3 routes
5. Update `BASE_URL` env variable and `API_BASE` in `index.html`
6. Open `index.html` in browser and start shortening!

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/shorten` | Create a short URL |
| `GET` | `/r/{short_code}` | Redirect to original URL |
| `GET` | `/stats/{short_code}` | Get click stats |

### Example

```bash
# Shorten a URL
curl -X POST https://YOUR_API_URL/prod/shorten \
  -H "Content-Type: application/json" \
  -d '{"long_url": "https://github.com/ramkumar"}'

# Response
{
  "short_url": "https://YOUR_API_URL/prod/r/aB3xYz",
  "short_code": "aB3xYz",
  "long_url": "https://github.com/ramkumar"
}

# Get stats
curl https://YOUR_API_URL/prod/stats/aB3xYz

# Response
{
  "short_code": "aB3xYz",
  "long_url": "https://github.com/ramkumar",
  "created_at": "2026-06-22T10:30:00",
  "click_count": 7
}
```

## 🛠️ Tech Stack

| Service | Purpose |
|---------|---------|
| AWS Lambda | Serverless compute (Python 3.12) |
| AWS DynamoDB | NoSQL database for storing URLs |
| AWS API Gateway | HTTP API routing |
| AWS IAM | Permissions and roles |
| HTML/CSS/JS | Frontend UI |

## 👨‍💻 Author

**Ramkumar** — B.Tech CSE (Data Science), Pragati Engineering College  
[LinkedIn](https://linkedin.com) · [GitHub](https://github.com) · [LeetCode](https://leetcode.com)

---

> Built as part of learning AWS Cloud fundamentals.
