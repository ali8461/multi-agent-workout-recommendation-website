from langflow.load import run_flow_from_json
from dotenv import load_dotenv
import requests
from typing import Optional
import json
import os

load_dotenv()

BASE_API_URL = "https://api.langflow.astra.datastax.com"
LANGFLOW_ID = "34c16f5c-70e4-4bb6-9c51-89a41a653efd"
APPLICATION_TOKEN = os.getenv("LANGFLOW_TOKEN")


def dict_to_string(obj, level=0):
    strings = []
    indent = "  " * level  # Indentation for nested levels

    if isinstance(obj, dict):
        for key, value in obj.items():
            if isinstance(value, (dict, list)):
                nested_string = dict_to_string(value, level + 1)
                strings.append(f"{indent}{key}: {nested_string}")
            else:
                strings.append(f"{indent}{key}: {value}")
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            nested_string = dict_to_string(item, level + 1)
            strings.append(f"{indent}Item {idx + 1}: {nested_string}")
    else:
        strings.append(f"{indent}{obj}")

    return ", ".join(strings)


def ask_ai(profile, question):
    url = "https://api.langflow.astra.datastax.com/lf/6b1b9570-5349-4fc2-a862-2f72983f22a5/api/v1/run/3567176f-ff76-4bcc-b898-6c2ad96f8e9e"

    payload = {
        "output_type": "text",
        "input_type": "text",
        "tweaks": {
            "TextInput-aSbbp": {
                "input_value": question
            },
            "TextInput-AVmFf": {
                # Convert dict to string
                "input_value": format_profile(profile)
            }
        }
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.getenv('LANGFLOW_ASK_AI_API_KEY')}"
    }

    response = requests.post(url, json=payload, headers=headers)
    response.raise_for_status()

    # Parse JSON
    response_json = response.json()

    # Extract final AI message text
    try:
        message = response_json["outputs"][0]["outputs"][0]["results"]["text"]["data"]["text"]
        return message
    except (KeyError, IndexError, TypeError):
        return "Something went wrong while parsing the AI response."


def format_profile(profile):
    # Convert dict into a human-readable profile string
    return (
        f"Name: {profile.get('name', '')}, "
        f"Gender: {profile.get('gender', '')}, "
        f"Age: {profile.get('age', '')}, "
        f"Height: {profile.get('height', '')} cm, "
        f"Weight: {profile.get('weight', '')} kg, "
        f"Activity Level: {profile.get('activity_level', '')}"
    )


def format_goals(goals):
    # Join the goal list into a single string
    return ", ".join(goals)


def get_macros(profile, goals):
    url = "https://api.langflow.astra.datastax.com/lf/6b1b9570-5349-4fc2-a862-2f72983f22a5/api/v1/run/58b89f86-d38b-4b08-a3a3-ec91b50bfd0a"

    # ✅ Format inputs
    formatted_profile = format_profile(profile)
    formatted_goals = format_goals(goals)

    payload = {
        "output_type": "text",
        "input_type": "text",
        "tweaks": {
            "TextInput-1phrq": {
                "input_value": formatted_profile
            },
            "TextInput-X0GD7": {
                "input_value": formatted_goals
            }
        }
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.getenv('LANGFLOW_GET_MACROS_API_KEY')}"
    }

    response = requests.post(url, json=payload, headers=headers)

    try:
        raw_macro_str = response.json(
        )["outputs"][0]["outputs"][0]["results"]["text"]["data"]["text"]
        macros = json.loads(raw_macro_str)
        return {
            "calories": int(macros.get("calories", 0)),
            "protein": int(macros.get("protein", 0)),
            "fat": int(macros.get("fat", 0)),
            "carbs": int(macros.get("carbs", 0))
        }
    except (KeyError, json.JSONDecodeError):
        return {"protein": 0, "calories": 0, "fat": 0, "carbs": 0}
