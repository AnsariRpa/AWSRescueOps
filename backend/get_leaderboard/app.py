import json
import os
from decimal import Decimal

import boto3


dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
leaderboard_table = dynamodb.Table(os.environ["LEADERBOARD_TABLE"])


def decimal_to_number(value):
    if isinstance(value, Decimal):
        return int(value) if value % 1 == 0 else float(value)
    return value


def lambda_handler(event, context):

    response = leaderboard_table.scan()
    players = response.get("Items", [])

    players.sort(
        key=lambda player: float(player.get("score", 0)),
        reverse=True
    )

    leaderboard = []

    for rank, player in enumerate(players, start=1):
        leaderboard.append({
            "rank": rank,
            "playerId": player.get("playerId"),
            "score": decimal_to_number(player.get("score", 0)),
            "percentage": decimal_to_number(
                player.get("percentage", 0)
            )
        })

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "GET,POST,OPTIONS"
        },
        "body": json.dumps({
            "leaderboard": leaderboard
        })
    }