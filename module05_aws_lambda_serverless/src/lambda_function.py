"""A beginner-friendly serverless task API handler for API Gateway HTTP API v2."""
import json
import uuid

SAMPLE_TASKS = [
    {"id": "task-001", "title": "Learn AWS Lambda", "completed": False},
    {"id": "task-002", "title": "Connect API Gateway", "completed": False},
]

def response(status_code, payload):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
        },
        "body": json.dumps(payload),
    }

def lambda_handler(event, context):
    """Handle GET /hello, GET /tasks and POST /tasks."""
    method = event.get("requestContext", {}).get("http", {}).get("method", "")
    path = event.get("rawPath", "/")

    if method == "GET" and path == "/hello":
        return response(200, {"message": "Hello from AWS Lambda!", "status": "success"})

    if method == "GET" and path == "/tasks":
        return response(200, {"tasks": SAMPLE_TASKS, "count": len(SAMPLE_TASKS)})

    if method == "POST" and path == "/tasks":
        raw_body = event.get("body") or "{}"
        try:
            body = json.loads(raw_body)
        except json.JSONDecodeError:
            return response(400, {"error": "Request body must contain valid JSON."})

        title = body.get("title")
        if not isinstance(title, str) or not title.strip():
            return response(400, {"error": "Please provide a non-empty 'title'."})

        task = {"id": str(uuid.uuid4()), "title": title.strip(), "completed": False}
        return response(201, {"message": "Task accepted (demo response).", "task": task})

    return response(404, {"error": "Route not found", "available_routes": [
        "GET /hello", "GET /tasks", "POST /tasks"
    ]})
