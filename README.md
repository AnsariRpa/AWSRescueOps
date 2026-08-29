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
