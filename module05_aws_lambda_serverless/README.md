# Module 05 – AWS Lambda & Serverless

**Training dates:** 12–15 December 2026  
**Level:** Intermediate  
**Project:** Serverless Task API using Amazon API Gateway + AWS Lambda (Python)

## 1. Project overview
Build a small HTTP API without provisioning or managing servers. Amazon API Gateway receives HTTP requests and invokes an AWS Lambda function. Lambda validates the request and returns JSON.

### Objectives covered
1. Understand serverless computing.
2. Learn AWS Lambda fundamentals.
3. Create and test a Lambda function.
4. Learn Amazon API Gateway basics.
5. Connect API Gateway with Lambda.
6. Build a simple serverless API.

## 2. Architecture
Client / Browser / curl → Amazon API Gateway (HTTP API) → AWS Lambda (Python) → JSON response.

API Gateway is the HTTP entry point. Lambda runs the handler when invoked. CloudWatch Logs can be used to review execution logs.

## 3. Repository structure
```text
module05-aws-lambda-serverless/
├── README.md
├── src/
│   └── lambda_function.py
├── events/
│   ├── get_event.json
│   └── post_event.json
├── tests/
│   └── test_lambda_function.py
├── docs/
│   ├── learning-notes.md
│   ├── deployment-guide.md
│   ├── api-testing.md
│   └── linkedin-post.md
├── template.yaml
└── .gitignore
```

## 4. API endpoints
| Method | Path | Purpose |
|---|---|---|
| GET | `/hello` | Returns a welcome message |
| GET | `/tasks` | Returns sample tasks |
| POST | `/tasks` | Accepts a task title and returns a created task response |

This starter project uses an in-memory sample list. It does not persist data between Lambda invocations. A database such as DynamoDB can be added in a later module.

## 5. Run locally
You need Python 3.10+.
```bash
python -m unittest discover -s tests -v
```

## 6. Deploy using AWS SAM
Prerequisites: an AWS account, AWS CLI configured with credentials, and AWS SAM CLI. See `docs/deployment-guide.md`.

```bash
sam build
sam deploy --guided
```
After deployment, copy the API endpoint from the output and test it using the commands in `docs/api-testing.md`.

## 7. Console-based alternative
You can create the Lambda function in the AWS Console, paste `src/lambda_function.py`, set the handler to `lambda_function.lambda_handler`, then create an API Gateway HTTP API integration pointing to the function. Detailed steps are in `docs/deployment-guide.md`.

## 8. What to submit
- GitHub repository containing this complete project.
- Live API URL after successful AWS deployment.
- LinkedIn post describing the project and what you learned.
- Evidence: screenshots of Lambda code/test result, API Gateway routes, and successful API response. Do not create fake screenshots or claim deployment if you have not deployed it.

## 9. Important note if you do not have an AWS account
You can still submit the GitHub repository, code, learning notes, local unit-test result, and LinkedIn post. Explain honestly that the live endpoint is pending AWS account access. Do not invent an API URL.

## 10. Cleanup
Delete the API and Lambda resources after testing if you no longer need them. Check the AWS Billing console for any charges. AWS pricing and free-tier eligibility can change.

## 11. References
- AWS Lambda Python handler: https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html
- API Gateway + Lambda: https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html
- API Gateway getting started: https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started.html
