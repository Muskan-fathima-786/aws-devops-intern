# API Testing

## Local unit tests
From the repository root:
```bash
python -m unittest discover -s tests -v
```

## Test after deployment
Replace `YOUR_API_URL` with the invoke URL from API Gateway. Do not include angle brackets.

### GET hello
```bash
curl YOUR_API_URL/hello
```
Expected response contains:
```json
{"message":"Hello from AWS Lambda!","status":"success"}
```

### GET tasks
```bash
curl YOUR_API_URL/tasks
```

### POST a task
```bash
curl -X POST YOUR_API_URL/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Complete Module 05"}'
```

Expected status: `201`.

### Negative test
```bash
curl -X POST YOUR_API_URL/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"  "}'
```
Expected status: `400`.

## Evidence checklist
- [ ] Lambda function created and code saved.
- [ ] Lambda console test succeeded.
- [ ] API Gateway HTTP API created.
- [ ] Routes and Lambda integration configured.
- [ ] GET `/hello` returns HTTP 200.
- [ ] GET `/tasks` returns HTTP 200.
- [ ] POST `/tasks` returns HTTP 201.
- [ ] Screenshot of successful API response saved in the GitHub repository.
