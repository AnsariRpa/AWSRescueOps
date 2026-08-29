import json
import os
from decimal import Decimal

import boto3


dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
scenarios_table = dynamodb.Table(os.environ["SCENARIOS_TABLE"])

def decimal_to_int(value):
    if isinstance(value, Decimal):
        return int(value)
    return value

def lambda_handler(event, context):
    response = scenarios_table.scan(
        FilterExpression="#status = :status",
        ExpressionAttributeNames={
            "#status": "status"
        },
        ExpressionAttributeValues={
            ":status": "active"
        }
    )

    scenarios = response.get("Items", [])

    if not scenarios:
        return {
            "statusCode": 404,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Headers": "Content-Type",
                "Access-Control-Allow-Methods": "GET,POST,OPTIONS"
            },
            "body": json.dumps({
                "message": "No active scenario is available."
            })
        }

    scenario = sorted(
        scenarios,
        key=lambda item: item.get("createdAt", ""),
        reverse=True
    )[0]

    player_scenario = {
        "scenarioId": scenario["scenarioId"],
        "createdAt": scenario["createdAt"],
        "status": scenario["status"],
        "title": scenario["title"],
        "location": scenario["location"],
        "emergencyType": scenario["emergencyType"],
        "difficulty": decimal_to_int(scenario["difficulty"]),
        "briefing": scenario["briefing"],
        "objectives": scenario["objectives"],
        "questions": [
            {
                "questionId": question["questionId"],
                "question": question["question"],
                "choices": [
                    {
                        "id": choice["id"],
                        "text": choice["text"]
                    }
                    for choice in question["choices"]
                ]
            }
            for question in scenario["questions"]
        ]
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "GET,POST,OPTIONS"
        },
        "body": json.dumps({
            "scenario": player_scenario
        })
    }