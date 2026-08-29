import base64
import json
import os
from datetime import datetime, timezone
from uuid import uuid4

import boto3


REGION = "us-east-1"

bedrock = boto3.client("bedrock-runtime", region_name=REGION)
s3 = boto3.client("s3", region_name=REGION)
dynamodb = boto3.resource("dynamodb", region_name=REGION)

scenarios_table = dynamodb.Table(os.environ["SCENARIOS_TABLE"])
assets_bucket = os.environ["ASSETS_BUCKET"]

NOVA_PRO = "amazon.nova-pro-v1:0"


SCENARIO_PROMPT = """
You are the AI Game Master for RescueOps AI, an emergency-response
decision simulation.

Create one realistic fictional emergency-response scenario.

Requirements:
- Completely fictional.
- Suitable for a general adult audience.
- Requires meaningful prioritization and resource-allocation decisions.
- Exactly 3 decision questions.
- Exactly 4 choices for each question.
- Clear best decisions, but do not make them obvious.
- Include realistic constraints such as limited resources,
  damaged infrastructure, time pressure, or competing priorities.
- Challenging but understandable.

Return ONLY valid JSON using exactly this structure:

{
  "title": "Short scenario title",
  "location": "Fictional location",
  "emergencyType": "Type of emergency",
  "difficulty": 1,
  "briefing": "Detailed situation briefing",
  "objectives": [
    "Objective 1",
    "Objective 2",
    "Objective 3"
  ],
  "questions": [
    {
      "questionId": "Q1",
      "question": "Decision question",
      "choices": [
        {
          "id": "A",
          "text": "Choice text"
        },
        {
          "id": "B",
          "text": "Choice text"
        },
        {
          "id": "C",
          "text": "Choice text"
        },
        {
          "id": "D",
          "text": "Choice text"
        }
      ]
    }
  ]
}

Validation:
- difficulty must be an integer from 1 to 10.
- Exactly 3 questions.
- Exactly 4 choices per question.
- Each choice must contain only id and text.
"""


SCORING_PROMPT = """
You are an expert emergency-management evaluator.

Evaluate the choices in the supplied emergency-response scenario.

For EVERY choice:
- Assign an integer score from 0 to 100.
- Provide a concise rationale explaining the score.
- The strongest decision for each question should receive the highest score.
- There must be exactly ONE highest-scoring choice per question.
- Scores should reflect realistic emergency-management effectiveness,
  prioritization, safety, resource allocation, and consequences.

Return ONLY valid JSON using exactly this structure:

{
  "questions": [
    {
      "questionId": "Q1",
      "choices": [
        {
          "id": "A",
          "score": 0,
          "rationale": "Explanation"
        },
        {
          "id": "B",
          "score": 0,
          "rationale": "Explanation"
        },
        {
          "id": "C",
          "score": 0,
          "rationale": "Explanation"
        },
        {
          "id": "D",
          "score": 0,
          "rationale": "Explanation"
        }
      ]
    }
  ]
}

Validation:
- Exactly the same question IDs as the supplied scenario.
- Exactly the same choice IDs as the supplied scenario.
- Every choice has a score and rationale.
- Every score is an integer from 0 to 100.
- Exactly one highest-scoring choice per question.
"""


def call_nova(prompt):
    response = bedrock.converse(
        modelId=NOVA_PRO,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "text": prompt
                    }
                ]
            }
        ],
        inferenceConfig={
            "maxTokens": 4000,
            "temperature": 0.7,
            "topP": 0.9
        }
    )

    text = response["output"]["message"]["content"][0]["text"].strip()

    if text.startswith("```"):
        text = text.replace("```json", "", 1)
        text = text.replace("```", "", 1)
        text = text.strip()

    return json.loads(text)


def generate_scenario():
    return call_nova(SCENARIO_PROMPT)


def score_scenario(scenario):
    scoring_input = (
        SCORING_PROMPT
        + "\n\nSCENARIO TO EVALUATE:\n"
        + json.dumps(scenario, ensure_ascii=False)
    )

    return call_nova(scoring_input)


def merge_scores(scenario, scoring):
    score_questions = {
        question["questionId"]: question
        for question in scoring.get("questions", [])
    }

    for question in scenario.get("questions", []):
        scored_question = score_questions.get(question["questionId"], {})

        score_choices = {
            choice["id"]: choice
            for choice in scored_question.get("choices", [])
        }

        for choice in question.get("choices", []):
            scored_choice = score_choices.get(choice["id"])

            if scored_choice:
                choice["score"] = int(scored_choice.get("score", 0))
                choice["rationale"] = scored_choice.get(
                    "rationale",
                    ""
                )
            else:
                choice["score"] = 0
                choice["rationale"] = ""

    return scenario


def save_scenario(scenario):
    scenario_id = f"scenario-{uuid4()}"
    created_at = datetime.now(timezone.utc).isoformat()

    item = {
        "scenarioId": scenario_id,
        "createdAt": created_at,
        "status": "active",
        **scenario
    }

    scenarios_table.put_item(Item=item)

    return item


def lambda_handler(event, context):
    scenario = generate_scenario()

    scoring = score_scenario(scenario)

    scenario = merge_scores(
        scenario,
        scoring
    )

    item = save_scenario(scenario)

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(
            {
                "message": "Scenario generated successfully.",
                "scenario": item
            }
        )
    }