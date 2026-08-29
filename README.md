# 🚨 RescueOps AI

**RescueOps AI** is a serverless emergency-response decision simulator built for the AWS Weekend Challenge.

The application presents users with dynamically generated emergency scenarios and asks them to make critical decisions under pressure. Each response is evaluated and scored, with results stored in Amazon DynamoDB and displayed on a live leaderboard.

---

# 🚀 Live Demo

**Application:**  
http://rescueops-ai-assetsbucket-5ngnj4caaugr.s3-website-us-east-1.amazonaws.com

**API:**  
https://m8bla0c3m3.execute-api.us-east-1.amazonaws.com/Prod

**GitHub Repository:**  
https://github.com/AnsariRpa/AWSRescueOps

---

# 🎯 What It Does

RescueOps AI simulates emergency-management scenarios where players must make decisions involving limited resources, competing priorities, and rapidly evolving crises.

The application:

1. Generates emergency scenarios using AI.
2. Stores scenarios in Amazon DynamoDB.
3. Presents the scenario through a web interface.
4. Presents multiple decision points to the player.
5. Evaluates the user's selected responses.
6. Calculates a score and percentage.
7. Stores the response and score in DynamoDB.
8. Updates the leaderboard.
9. Displays the player's evaluation and decision rationale.
10. Allows players to view leaderboard rankings.

---

# 🏗️ Architecture

    RescueOps AI Web Frontend
            │
            │ Amazon S3
            ▼
       API Gateway
            │
            ├───────────────┬────────────────┐
            ▼               ▼                ▼
      Generate          Get Scenario     Submit Response
       Scenario            Lambda             Lambda
        Lambda                │                │
            │                 │                │
            └─────────────────┴────────────────┘
                              │
                              ▼
                       Amazon DynamoDB
                    ┌─────────┼─────────┐
                    │         │         │
                Scenarios  Responses  Leaderboard

---

# ☁️ AWS Services

- **AWS Lambda** — Serverless backend functions
- **Amazon API Gateway** — REST API
- **Amazon DynamoDB** — Scenario, response, and leaderboard storage
- **Amazon S3** — Static frontend hosting
- **AWS SAM** — Infrastructure definition and deployment
- **Amazon EventBridge** — Scheduled scenario generation

---

# 🔌 API Endpoints

## Get Active Scenario

    GET /Prod/scenario

Returns the currently active emergency scenario.

## Submit Response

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

## Get Leaderboard

    GET /Prod/leaderboard

Returns the current player rankings.

---

# 🎮 Simulation Flow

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

---

# 📁 Project Structure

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

---

# 🛠️ Local Development

## Prerequisites

- Python 3.14+
- AWS CLI
- AWS SAM CLI
- Configured AWS credentials

## Validate

    sam validate

## Build

    sam build

## Deploy

    sam deploy

## Run Frontend Locally

From the project root:

    python -m http.server 8080 -d frontend

Then open:

    http://localhost:8080

---

# 🧪 Testing

The deployed application has been tested end-to-end.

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

The deployed APIs were independently tested for:

- Scenario generation
- Scenario retrieval
- Response submission
- Score calculation
- Response persistence
- Leaderboard update
- Leaderboard retrieval

The complete user flow was also tested through the deployed S3 website, from loading an active scenario through submitting decisions and receiving the final response evaluation.

---

# 🔐 Security Considerations

The application uses AWS IAM roles and resource-specific permissions for Lambda functions.

The current deployment is optimized for a hackathon/demo environment and uses a publicly accessible S3 static website endpoint.

A production deployment could further improve security through:

- Amazon CloudFront
- HTTPS
- AWS WAF
- Authentication
- More restrictive S3 access
- Player/session identity
- API throttling
- Stronger request validation
- Additional Bedrock output validation

---

# 🔮 Future Enhancements

Potential extensions include:

- 👤 Player authentication and profiles
- 🎮 Multiple concurrent scenarios
- 🧩 Scenario difficulty progression
- ⏱️ Time-based decision making
- 📈 Player performance analytics
- 🏅 Achievements and badges
- 🌎 Regional disaster scenarios
- 🤝 Multiplayer emergency coordination
- 📋 AI-generated after-action reports
- 🧠 Adaptive scenarios based on player performance
- 🗺️ Real-world map integration
- 🔊 Voice-based emergency briefings

---

# 💡 Why RescueOps AI?

Emergency response requires decisions under uncertainty, limited resources, time pressure, and competing priorities.

RescueOps AI turns these challenges into an interactive simulation where users can **experience the consequences of emergency-management decisions** rather than simply reading about them.

The combination of generative AI, serverless AWS architecture, dynamic scenarios, decision evaluation, and persistent scoring creates an extensible foundation for emergency-response training and decision intelligence.

---

# 📜 License

This project was created as part of an AWS weekend challenge.

The scenarios generated by the application are fictional and intended for simulation purposes only.
