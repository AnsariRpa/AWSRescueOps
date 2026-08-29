# RescueOps AI

**RescueOps AI** is a serverless emergency-response decision simulator built for the AWS Weekend Challenge.

The application presents users with dynamically generated emergency scenarios and asks them to make critical decisions under pressure. Each response is evaluated and scored, with results stored in DynamoDB and displayed on a live leaderboard.

## 🚨 Live Demo

**Application:**  
http://rescueops-ai-assetsbucket-5ngnj4caaugr.s3-website-us-east-1.amazonaws.com

**API:**  
https://m8bla0c3m3.execute-api.us-east-1.amazonaws.com/Prod

## 🎯 What It Does

1. Generates an emergency scenario using AI.
2. Stores the scenario in Amazon DynamoDB.
3. Presents the scenario and decision points through a web interface.
4. Evaluates the user's selected responses.
5. Calculates a score and percentage.
6. Stores the response and score in DynamoDB.
7. Displays a leaderboard ranking players by score.

## 🏗️ Architecture

```text
                    ┌─────────────────────┐
                    │     RescueOps AI     │
                    │     Web Frontend     │
                    │      Amazon S3       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │    API Gateway      │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
       ┌─────────────┐  ┌─────────────┐  ┌──────────────┐
       │  Generate   │  │    Get      │  │   Submit     │
       │  Scenario   │  │  Scenario   │  │   Response   │
       │   Lambda    │  │   Lambda    │  │    Lambda    │
       └──────┬──────┘  └──────┬──────┘  └──────┬───────┘
              │                │                │
              └────────────────┼────────────────┘
                               ▼
                    ┌─────────────────────┐
                    │   Amazon DynamoDB   │
                    │                     │
                    │ • Scenarios         │
                    │ • Responses         │
                    │ • Leaderboard       │
                    └─────────────────────┘
☁️ AWS Services
AWS Lambda — Serverless backend functions
Amazon API Gateway — REST API
Amazon DynamoDB — Scenario, response, and leaderboard storage
Amazon S3 — Static frontend hosting
AWS SAM — Infrastructure definition and deployment
Amazon EventBridge — Scheduled scenario generation
🔌 API Endpoints
Get Active Scenario
GET /Prod/scenario

Returns the currently active emergency scenario.

Submit Response
POST /Prod/response

Example request:

{
  "playerId": "test-player-001",
  "scenarioId": "scenario-example",
  "answers": {
    "Q1": "A",
    "Q2": "B",
    "Q3": "C"
  }
}
Get Leaderboard
GET /Prod/leaderboard

Returns the current player rankings.

🎮 Simulation Flow
User opens RescueOps AI
        ↓
Active emergency scenario is loaded
        ↓
User reviews briefing and objectives
        ↓
User makes decisions
        ↓
Responses submitted to API
        ↓
Lambda evaluates decisions
        ↓
Score calculated
        ↓
Response stored in DynamoDB
        ↓
Leaderboard updated
        ↓
User receives evaluation and rationale
📁 Project Structure
RescueOpsAI/
│
├── backend/
│   ├── generate_scenario/
│   │   ├── app.py
│   │   └── requirements.txt
│   │
│   ├── get_scenario/
│   │   └── app.py
│   │
│   ├── submit_response/
│   │   └── app.py
│   │
│   └── get_leaderboard/
│       └── app.py
│
├── frontend/
│   ├── index.html
│   ├── app.js
│   └── style.css
│
├── prompts/
│   └── scenario generation prompts
│
├── template.yaml
├── samconfig.toml
├── README.md
└── .gitignore
🛠️ Local Development
Prerequisites
Python 3.14+
AWS CLI
AWS SAM CLI
Configured AWS credentials
Validate
sam validate
Build
sam build
Deploy
sam deploy
Run Frontend Locally

From the project root:

python -m http.server 8080 -d frontend

Then open:

http://localhost:8080
🧪 Testing

The backend APIs can be tested directly using AWS CLI or PowerShell.

Example:

Invoke-RestMethod `
  -Uri "https://m8bla0c3m3.execute-api.us-east-1.amazonaws.com/Prod/scenario" `
  -Method Get
🔐 Security

The application uses AWS-managed IAM permissions and serverless AWS services.

The frontend is hosted as a static S3 website, while backend operations are performed through API Gateway and Lambda.

🏆 Challenge Goal

RescueOps AI demonstrates how serverless AWS services can be combined with AI-generated scenarios to create an interactive emergency-response decision simulator.

The goal is to make users think through realistic crisis situations, prioritize limited resources, and understand the consequences of their decisions.
