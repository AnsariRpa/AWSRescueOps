# 🚨 RescueOps AI

**AI-Powered Emergency Response Decision Simulator**

RescueOps AI is a serverless emergency-response simulation that uses generative AI to create realistic fictional disaster scenarios and challenge users to make critical decisions under pressure.

Players assess an emergency, prioritize limited resources, make three response decisions, and receive an effectiveness score with decision-level rationale. Results are stored and surfaced through a live leaderboard.

## 🌐 Live Demo

**RescueOps AI:**  
http://rescueops-ai-assetsbucket-5ngnj4caaugr.s3-website-us-east-1.amazonaws.com

## 🎯 What It Does

RescueOps AI simulates the role of an emergency-response coordinator.

Each scenario presents:

- A fictional emergency
- A detailed situation briefing
- Critical objectives
- Three decision points
- Four possible choices per decision
- Different effectiveness scores
- AI-generated rationale for each choice

The player must balance competing priorities such as:

- Saving lives
- Evacuating vulnerable populations
- Allocating limited emergency resources
- Protecting critical infrastructure
- Managing communication
- Maintaining operational continuity

After submission, the system evaluates the player's decisions and calculates an overall response score.

---

## ✨ Key Features

### 🤖 Generative AI Scenario Creation

Amazon Bedrock generates unique emergency-response scenarios dynamically.

Scenarios include:

- Emergency type
- Location
- Difficulty
- Situation briefing
- Objectives
- Decision questions
- Response choices
- Effectiveness scoring
- Decision rationales

### 🎨 AI-Generated Scenario Imagery

Amazon Bedrock image generation creates a visual representation of the emergency scenario and stores the generated image in Amazon S3.

### 🧠 Decision-Based Simulation

The application is designed around **decision making rather than simple question answering**.

Each decision represents a realistic emergency-management trade-off where multiple options may appear reasonable, but some approaches are more effective than others.

### 📊 Dynamic Scoring

Each choice carries an effectiveness score.

The system calculates:

- Total score
- Maximum possible score
- Overall percentage
- Per-question result
- Decision rationale

### 🏆 Leaderboard

Player results are persisted in Amazon DynamoDB and displayed through a leaderboard.

---

# 🏗️ Architecture

```text
                        ┌──────────────────────┐
                        │     Web Browser      │
                        │   RescueOps Frontend │
                        └──────────┬───────────┘
                                   │
                                   ▼
                        ┌──────────────────────┐
                        │      Amazon S3       │
                        │   Static Frontend    │
                        └──────────┬───────────┘
                                   │
                                   ▼
                        ┌──────────────────────┐
                        │    API Gateway       │
                        └──────────┬───────────┘
                                   │
                  ┌────────────────┼────────────────┐
                  │                │                │
                  ▼                ▼                ▼
          ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
          │ Get Scenario │ │   Submit     │ │ Get          │
          │    Lambda    │ │   Response   │ │ Leaderboard  │
          │              │ │    Lambda    │ │    Lambda    │
          └──────┬───────┘ └──────┬───────┘ └──────┬───────┘
                 │                │                │
                 ▼                ▼                ▼
          ┌──────────────────────────────────────────────┐
          │              Amazon DynamoDB                 │
          │                                              │
          │  Scenarios │ Responses │ Leaderboard        │
          └──────────────────────────────────────────────┘

                         ▲
                         │
                  ┌──────┴───────┐
                  │ Amazon       │
                  │ Bedrock      │
                  │              │
                  │ Nova Pro     │
                  │ Nova Canvas  │
                  └──────────────┘
```
☁️ AWS Services Used
AWS Service	Purpose
Amazon Bedrock	Generative AI for emergency scenarios and imagery
Amazon Nova Pro	Scenario generation
Amazon Nova Canvas	Scenario image generation
AWS Lambda	Serverless application logic
Amazon API Gateway	REST API endpoints
Amazon DynamoDB	Scenarios, responses and leaderboard persistence
Amazon S3	Static frontend hosting and generated assets
AWS SAM	Infrastructure-as-code and deployment
Amazon CloudFormation	Infrastructure provisioning
Amazon CloudWatch	Lambda logging and troubleshooting
🔄 Application Flow
1. Scenario Generation

A scheduled or manually invoked Lambda function requests a new scenario from Amazon Bedrock.

Generate Scenario Lambda
        ↓
Amazon Bedrock
        ↓
Structured Scenario
        ↓
Amazon Bedrock Image Generation
        ↓
Amazon S3
        ↓
Amazon DynamoDB
2. Scenario Retrieval

The frontend requests the active scenario:

Browser
   ↓
GET /scenario
   ↓
API Gateway
   ↓
GetScenario Lambda
   ↓
DynamoDB
   ↓
Scenario JSON
   ↓
Browser
3. Player Decision

The player answers three emergency-response questions.

4. Response Evaluation
Player Answers
      ↓
POST /response
      ↓
SubmitResponse Lambda
      ↓
Retrieve Scenario
      ↓
Evaluate Choices
      ↓
Calculate Score
      ↓
Store Response
      ↓
Update Leaderboard
      ↓
Return Results
5. Leaderboard
GET /leaderboard
       ↓
API Gateway
       ↓
Lambda
       ↓
DynamoDB
       ↓
Ranked Results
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
├── template.yaml
├── README.md
└── .gitignore
🚀 Deployment
Prerequisites

Install:

AWS CLI
AWS SAM CLI
Python 3.14
An AWS account with the required permissions
Amazon Bedrock model access in the deployment region
Build

From the project root:

sam validate
sam build
Deploy
sam deploy

The SAM template provisions the application infrastructure and Lambda functions.

The deployed stack is:

rescueops-ai

Region:

us-east-1
🔌 API Endpoints

Base API:

https://m8bla0c3m3.execute-api.us-east-1.amazonaws.com/Prod
Get Scenario
GET /scenario

Returns the active RescueOps scenario.

Submit Response
POST /response

Example request:

{
  "playerId": "player-001",
  "scenarioId": "scenario-example",
  "answers": {
    "Q1": "A",
    "Q2": "C",
    "Q3": "B"
  }
}
Get Leaderboard
GET /leaderboard

Returns ranked player results.

🧪 Testing

The deployed application has been tested end-to-end:

Scenario Generation
        ↓
Scenario Retrieval
        ↓
Frontend Rendering
        ↓
Player Decisions
        ↓
Response Submission
        ↓
Score Calculation
        ↓
Response Persistence
        ↓
Leaderboard Update
        ↓
Leaderboard Retrieval
🔐 Security Considerations

The application uses AWS IAM roles and resource-specific permissions for Lambda functions.

The current deployment is optimized for a hackathon/demo environment and uses a publicly accessible S3 static website endpoint.

A production deployment could further improve security through:

Amazon CloudFront
HTTPS
AWS WAF
Authentication
More restrictive S3 access
Player/session identity
API throttling
Stronger request validation
Additional Bedrock output validation
🔮 Future Enhancements

Potential extensions include:

👤 Player authentication and profiles
🎮 Multiple concurrent scenarios
🧩 Scenario difficulty progression
⏱️ Time-based decision making
📈 Player performance analytics
🏅 Achievements and badges
🌎 Regional disaster scenarios
🤝 Multiplayer emergency coordination
📋 AI-generated after-action reports
🧠 Adaptive scenarios based on player performance
🗺️ Real-world map integration
🔊 Voice-based emergency briefings
💡 Why RescueOps AI?

Emergency response requires decisions under uncertainty, limited resources, time pressure, and competing priorities.

RescueOps AI turns these challenges into an interactive simulation where users can experience the consequences of emergency-management decisions rather than simply reading about them.

The combination of generative AI, serverless AWS architecture, dynamic scenarios, decision evaluation, and persistent scoring creates an extensible foundation for emergency-response training and decision intelligence.

📜 License

This project was created as part of an AWS weekend challenge.

The scenarios generated by the application are fictional and intended for simulation purposes only.
