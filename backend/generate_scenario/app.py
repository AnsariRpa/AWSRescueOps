import json
import os
from datetime import datetime, timezone

import boto3


dynamodb = boto3.resource("dynamodb")

scenarios_table = dynamodb.Table(
    os.environ["SCENARIOS_TABLE"]
)


def lambda_handler(event, context):
    scenario_id = datetime.now(timezone.utc).strftime(
        "test-%Y%m%d%H%M%S"
    )

    scenario = {
        "scenarioId": scenario_id,
        "date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "title": "RescueOps Test Scenario",
        "description": "Initial backend connectivity test.",
        "difficulty": 5,
        "status": "draft"
    }

    scenarios_table.put_item(Item=scenario)

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "message": "Scenario generator is working.",
            "scenarioId": scenario_id
        })
    }