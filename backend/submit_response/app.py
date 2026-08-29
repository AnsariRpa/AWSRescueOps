import json
import os
from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

import boto3


dynamodb = boto3.resource("dynamodb", region_name="us-east-1")

responses_table = dynamodb.Table(os.environ["RESPONSES_TABLE"])
leaderboard_table = dynamodb.Table(os.environ["LEADERBOARD_TABLE"])
scenarios_table = dynamodb.Table(os.environ["SCENARIOS_TABLE"])


CORS_HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Allow-Methods": "GET,POST,OPTIONS"
}


def lambda_handler(event, context):

    body = event.get("body", event)

    if isinstance(body, str):
        body = json.loads(body)

    player_id = body.get("playerId")
    scenario_id = body.get("scenarioId")
    answers = body.get("answers", {})

    if not player_id or not scenario_id or not answers:
        return {
            "statusCode": 400,
            "headers": CORS_HEADERS,
            "body": json.dumps({
                "message": "playerId, scenarioId and answers are required."
            })
        }

    scenario_response = scenarios_table.get_item(
        Key={"scenarioId": scenario_id}
    )

    scenario = scenario_response.get("Item")

    if not scenario:
        return {
            "statusCode": 404,
            "headers": CORS_HEADERS,
            "body": json.dumps({
                "message": "Scenario not found."
            })
        }

    total_score = 0
    max_possible_score = 0
    results = []

    for question in scenario.get("questions", []):

        choices = question.get("choices", [])

        # Calculate the maximum possible score independently
        # of the player's submitted answer.
        question_scores = [
            int(choice.get("score", 0))
            for choice in choices
        ]

        if question_scores:
            max_possible_score += max(question_scores)

        question_id = question["questionId"]
        selected_choice = answers.get(question_id)

        if not selected_choice:
            continue

        selected = next(
            (
                choice
                for choice in choices
                if choice["id"] == selected_choice
            ),
            None
        )

        if selected is None:
            continue

        score = int(selected.get("score", 0))
        total_score += score

        results.append({
            "questionId": question_id,
            "selectedChoice": selected_choice,
            "score": score,
            "rationale": selected.get("rationale", "")
        })

    percentage = round(
        (total_score / max_possible_score) * 100,
        2
    ) if max_possible_score > 0 else 0

    response_id = f"response-{uuid4()}"
    submitted_at = datetime.now(timezone.utc).isoformat()

    response_item = {
        "responseId": response_id,
        "playerId": player_id,
        "scenarioId": scenario_id,
        "submittedAt": submitted_at,
        "score": Decimal(str(total_score)),
        "percentage": Decimal(str(percentage)),
        "results": results
    }

    responses_table.put_item(Item=response_item)

    leaderboard_table.put_item(
        Item={
            "playerId": player_id,
            "score": Decimal(str(total_score)),
            "percentage": Decimal(str(percentage)),
            "lastScenarioId": scenario_id,
            "lastSubmittedAt": submitted_at
        }
    )

    return {
        "statusCode": 200,
        "headers": CORS_HEADERS,
        "body": json.dumps({
            "message": "Response submitted successfully.",
            "responseId": response_id,
            "playerId": player_id,
            "scenarioId": scenario_id,
            "score": total_score,
            "percentage": percentage,
            "results": results
        })
    }