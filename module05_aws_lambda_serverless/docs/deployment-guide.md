# Deployment Guide

## Option A – Deploy with AWS SAM (recommended repeatable method)

### Prerequisites
1. AWS account.
2. AWS CLI installed and configured (`aws configure`).
3. AWS SAM CLI installed.
4. Python runtime supported by Lambda and SAM.

### Steps
1. Open a terminal in the project root.
2. Build:
   ```bash
   sam build
   ```
3. Deploy interactively:
   ```bash
   sam deploy --guided
   ```
4. Provide a stack name, choose a region, and confirm deployment settings.
5. When deployment finishes, copy the `ApiUrl` output.
6. Test the endpoint using `docs/api-testing.md`.

### Remove resources
```bash
sam delete
```
Review the AWS console and billing page after cleanup.

## Option B – AWS Console (manual learning path)
1. Open AWS Console → Lambda → Create function.
2. Choose Author from scratch.
3. Function name: `module05-task-api`.
4. Runtime: Python 3.12 (or a currently supported Python runtime).
5. Create the function.
6. Open `src/lambda_function.py`, copy its code into the Lambda editor, and save.
7. Set the handler to `lambda_function.lambda_handler` if you upload the file under that name.
8. Test the Lambda function with an API Gateway HTTP API v2 event. Example event files are in `events/`.
9. Open API Gateway → Create API → HTTP API.
10. Add a Lambda integration and select `module05-task-api`.
11. Create routes: `GET /hello`, `GET /tasks`, and `POST /tasks`.
12. Create/deploy the stage (automatic deployment can be enabled).
13. Copy the Invoke URL and append `/hello` or `/tasks` when testing.

## Permissions and security
- Allow API Gateway to invoke the Lambda function; the console integration normally configures the required permission.
- Use least-privilege IAM permissions.
- Do not put AWS access keys in source code or GitHub.
- For a public production API, configure authentication/authorization, throttling, and suitable CORS rules.

## Cost note
AWS charges depend on usage, region, and related services. Check current AWS pricing and your account's Free Tier eligibility before deploying. Delete resources when finished.
