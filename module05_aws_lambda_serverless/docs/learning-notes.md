# Learning Notes – AWS Lambda & Serverless

## 1. What is serverless computing?
Serverless computing lets developers run application code without managing the underlying servers. The cloud provider manages infrastructure capacity and much of the operational work. Serverless does not mean that servers do not exist; it means the user does not manage them directly.

## 2. What is AWS Lambda?
AWS Lambda is a compute service that runs code in response to events. You upload code as a function, configure its runtime and permissions, and invoke it through an event source such as API Gateway. Lambda can scale automatically based on incoming requests.

**Key terms**
- Function: the code and configuration that Lambda runs.
- Handler: the entry-point function called by the Lambda runtime.
- Event: input data sent to the function.
- Context: runtime information about the invocation.
- Runtime: language environment such as Python.
- Timeout: maximum time allowed for one invocation.
- Memory: memory allocated to the function.
- Execution role: IAM role that gives the function permission to access AWS services.
- CloudWatch Logs: place to inspect function logs.

## 3. What is Amazon API Gateway?
Amazon API Gateway is a managed service for creating and managing APIs. It accepts client requests and routes them to backend integrations such as Lambda.

### HTTP API vs REST API
- HTTP API: lightweight option for common HTTP API workloads.
- REST API: offers additional features and customization.
- Choose based on the project requirements.

## 4. How API Gateway connects to Lambda
1. A client sends an HTTP request.
2. API Gateway matches the route and method.
3. API Gateway invokes the configured Lambda function.
4. Lambda reads the event and runs the handler.
5. Lambda returns a response with status code, headers, and body.
6. API Gateway sends the HTTP response to the client.

## 5. Advantages
- No server provisioning or patching by the developer.
- Automatic scaling.
- Pay-per-use pricing model (subject to service pricing and other charges).
- Integrates with many AWS services.
- Useful for event-driven applications and APIs.

## 6. Limitations / points to consider
- Cold starts can add latency.
- Execution time, memory, payload, and concurrency have service limits.
- Stateless design is recommended; do not rely on local memory for permanent data.
- Permissions and API security must be configured carefully.
- Monitor logs, errors, latency, and cost.

## 7. Interview questions and short answers
**Q1. What is serverless?**  
Serverless is a cloud model where the provider manages the servers and I focus on writing and running application code.

**Q2. What is AWS Lambda?**  
AWS Lambda is an event-driven compute service that runs code without managing servers.

**Q3. What is a Lambda handler?**  
It is the entry-point function that Lambda calls when the function is invoked.

**Q4. What is an event in Lambda?**  
An event is the input data passed to the function.

**Q5. What is API Gateway?**  
API Gateway is a managed service used to create HTTP APIs and connect client requests to backend services such as Lambda.

**Q6. How do API Gateway and Lambda work together?**  
API Gateway receives the HTTP request, invokes Lambda, and returns Lambda's response to the client.

**Q7. What is a cold start?**  
A cold start is the extra initialization time when Lambda creates a new execution environment before running a function.

**Q8. Where can you check Lambda logs?**  
In Amazon CloudWatch Logs.

**Q9. Why does Lambda need an IAM role?**  
The execution role grants the function permission to access the AWS resources it needs.

**Q10. Is Lambda suitable for storing permanent data in a local file?**  
No. Use a managed data store such as DynamoDB or RDS for persistent application data.
