# Captstone projects

## AI Engineer Production Track: Alex (Agentic Learning Equities eXplainer)

Completed December 2026

### Description
Alex is an AI-powered personal financial planner that will help users manage their investment portfolios and plan for retirement. 

Alex will help users:
1. Understand their investment portfolios
2. Plan for retirement
3. Get personalized financial advice
4. Track market trends and opportunities

### Solution architecture
Alex is a SaaS product that provides insights on users' equity portfolios through reports and charts. 
Alex is integrated with Clerk for user management and the database architecture keeps user data separate.

Alex is a production AI system featuring:
- Multi-agent collaboration: 5 specialized AI agents working together via orchestration
- Serverless architecture: Lambda, Aurora Serverless v2, App Runner, API Gateway, SQS
- Cost-optimized vector storage: S3 Vectors (90% cheaper than OpenSearch)
- Real-time financial analysis: Portfolio management, retirement projections, market research
- Production-grade practices: Observability, guardrails, security, monitoring
- Full-stack application: NextJS React frontend with Clerk authentication

It covers all the non-functional requirements of a Producion system:
- **Scalable**: Serverless architecture automatically handles load from 1 to 1,000,000+ users
- **Secure**: Multi-layered security with IAM, JWT auth, API throttling, CORS, XSS protection, and secrets management
- **Robust & Monitored**: Comprehensive CloudWatch logging, dashboards, alarms, and SQS dead-letter queues for reliability
- **Guarded**: Input validation, output verification, retry logic, and graceful error handling protect against AI failures
- **Explainable**: AI decisions include rationale (chain-of-thought reasoning), audit trails track all operations, and reasoning is transparent
- **Observable**: Complete LangFuse integration provides traces, token usage, costs, and performance metrics for every AI interaction
- **Documented**: public callable endpoints include Swagger API documentation

Components:
- Ingestion Pipeline: document ingestion (Lambda) consisting of:
    1. Researcher Agent (Lambda with Function URL) - Generates investment analysis using Bedrock OSS models in eu-west-1
    2. Ingest Pipeline (Lambda) - Processes and stores documents
    3. Vector Database (S3 Vectors) - Cost-effective semantic search
    4. Embedding Model (SageMaker) - Creates semantic representations
    5. Automated Scheduler (EventBridge + Lambda) - Optional, runs research every 2 hours
- Agents: 
    Researcher (see Ingestion Pipeline)
    Planner (Orchestrator): conductor of AI orchestra
    Tagger: classifies and tags financial instruments
    Reporter: creates detailed portfolio analysis reports
    Charter: creates data visualizations for a portfolio
    Retirement: projects retirement scenarios with Monte Carlo simulations
- Embeddings generator: converts text into numerical vectors that can be searched and compared (Knowledge Base)
- Database schema consisting of users, accounts, positions, instruments and jobs tables

### Architecture Best Practices

#### Security Highlights

The application implements several security best practices:

1. **Authentication**: Clerk handles all auth complexity
    - tokens expire after 1 hour
    - JKWS endpoint for key rotation (Clerk automatically rotates signing keys for security)
2. **JWT Validation**: Every API request validates tokens
3. **HTTPS Only**: CloudFront enforces SSL
4. **Input Validation**: Pydantic validates all data
5. **CORS Protection**: Restricts origins
6. **Secrets Management**: Uses AWS Secrets Manager
7. **IAM Least Privilege Access**: Each Lambda function has minimal required permissions
8. **API Gateway Throttling**: protection against DDoS and abuse
9. **XSS Protection**: prevention against XSS malicious script injection attacks

#### Performance Optimizations

1. **CDN Caching**: Static assets cached globally
2. **Code Splitting**: NextJS automatically splits bundles
3. **API Response Caching**: CloudFront caches GET requests
4. **Database Connection Pooling**: Data API handles pooling
5. **Parallel Agent Execution**: Agents run simultaneously

#### Scalability Design

The architecture scales automatically:
- **CloudFront**: Handles millions of requests
- **API Gateway**: Auto-scales to demand
- **Lambda**: Concurrent execution up to 1000
- **Aurora Serverless**: Scales ACUs as needed
- **SQS**: Manages queue automatically

### Patterns

#### Agent Collaboration Pattern
```
User Request → SQS Queue → Planner (Orchestrator)
                            ├─→ Tagger (if needed)
                            ├─→ Reporter ──┐
                            ├─→ Charter ───┼─→ Results → Database
                            └─→ Retirement ┘
```
- Asynchronous Triggering: SQS decouples request from processing
- Pre-processing: Orchestrator handles data preparation
- Parallel Execution: Agents work simultaneously when possible
- Isolated Writes: Each agent writes to its own database field
- Atomic Completion: Job marked complete only when all succeed

### Error Handling
The system handles errors gracefully:
- Automatic retries with exponential backoff for rate limits
- Dead letter queue for failed messages
- Detailed logging for debugging
- Database tracks error states

### Skills acquired
1. Deploy and manage production AI infrastructure on AWS
2. Implement multi-agent systems using the OpenAI Agents SDK
3. Integrate AWS Bedrock (with Nova Pro model) for LLM capabilities
4. Build cost-effective vector search with S3 Vectors and SageMaker embeddings
5. Create serverless agent orchestration with SQS and Lambda
6. Deploy a complete full-stack SaaS application
7. Implement enterprise features: monitoring, observability, guardrails, security

### Technology stack
Python
- Pydantic data validation
- Tenacity library for rate limit handling & retry 
OpenAI Agents SDK - used for agent orchestration and Tracing
- note: OpenAI API key is required for the OpenAI Agents SDK's tracing functionality (to monitor and debug agent execution)
LiteLLM - to connect to Bedrock
AWS IAM - Permissions (users, groups and policies incl. custom)
AWS Secrets Manager for credentials
AWS SageMaker - Serverless Endpoint for Embedding generation using HuggingFace 'all-MiniLM-L6-V2' model 
AWS S3 - deployable Lambda packages, NextJS static files
AWS S3 Vectors - for vector storage 
AWS Lambda - document ingestion + 6 agents (Researcher, Planner, Tagger, Reporter, Charter, Retirement) + FastAPI Endpoints
    - Each lambda function is implemented using OpenAI Agents SDK with simple, idiomatic code.
AWS API Gatewway - with API keu auth
AWS Bedrock - LLM model usage: Amazon Nova pro model ('eu.amazon.nova-pro-v1:0'); 
    - Alternative GPT OSS 120B ('gpt-oss-120b') or OSS 20B ('gpt-oss-20b'); Claude Sonnet
Playwright MCP server - for web browsing and data retrieval
AWS EventBridge scheduler - for triggering Ingestion Pipeline on a regular basis
AWS Data API - removes need to use VPC, security groups and connection management
AWS Aurora Serverless v2 - using PostgreSQL
AWS SQS - used for event-driven orchestration
Clerk Authentication
FastAPI - expose REST endpoints (within a Lambda)
Frontend:
- React
- NextJS (using Pages Router)
- Tailwind CSS
AWS CloudFront CDN
AWS CloudWatch - dashboards and alarms
AWS ECR repository
Polygon (Massive) Market Data Provider
LangFuse Observability
OpenAI Traces
Terraform - IaC configuration
Dockers - used for packaging deployable images (as .zip files)
[App Runner] ~ decomissioned; superceeded by AWS Lambda with a public Function URL

### Tooling
Cursor
- with "Markdown Preview Mermaind Support" extension for rendering architecture diagrams
Python: uv (pacakage manager), pip
AWS CLI
Terraform
HuggingFace
AWS Console
Docker

### Testing approach
Each agent directory has two test files:
- Local testing with optional mocks (uses `MOCK_LAMBDAS=true`)
- AWS deployment testing (actual Lambda invocations)

### Cost Analysis

Summary
- Lambda: < $1/month (pay per invocation)
- API Gateway: < $4/month (1M requests free tier)
- Aurora: $43-60/month (biggest cost)
- S3 & CloudFront: < $1/month for development
- SQS: < $1/month
- CloudWatch: < $5/month
- Bedrock: $0.01-0.10 per analysis

Total: ~$50-70/month during development

SageMaker Serverless Endpoint:
- Scales to zero: No charges when not in use
- Request pricing: ~$0.00002 per second of compute
- Memory: 3GB allocated (AWS default limit for serverless)
- Estimated cost: $1-2/month for typical usage (1000 requests/day)

S3 Vectors	~$20-30 monthly estimate

Aurora Serverless v2 costs approximately:
- Minimum capacity (0.5 ACU): ~$43/month
- Running normally: $1.44-$2.88/day

### References
Context Engineeering: https://www.philschmid.de/context-engineering