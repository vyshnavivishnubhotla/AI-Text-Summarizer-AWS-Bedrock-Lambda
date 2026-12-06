# AI Text Summarizer using Amazon Bedrock and AWS Lambda

## Project Overview

This project demonstrates an AI-powered text summarization application built using Amazon Bedrock and AWS Lambda.

It uses the Amazon Nova Micro foundation model to process user prompts and generate concise, meaningful summaries.

The application is implemented as a serverless solution, without needing to manage servers.

## Architecture

User Prompt → AWS Lambda → Amazon Bedrock (Nova Micro) → Generated Summary

## AWS Services Used

- *Amazon Bedrock:* Provides access to the Amazon Nova Micro foundation model.
- *AWS Lambda:* Runs the Python application and processes user prompts.
- *AWS IAM:* Manages permissions securely between AWS services.
- *Amazon CloudWatch:* Stores Lambda execution logs for monitoring.

## Technologies

- Python
- Boto3 (AWS SDK for Python)
- Amazon Nova Micro
- AWS Lambda
- Amazon Bedrock

## Project Features

- Accepts text prompts from a Lambda test event.
- Sends prompts to Amazon Nova Micro through Amazon Bedrock.
- Generates AI-powered summaries and explanations.
- Returns the generated response in JSON format.
- Handles errors and returns an appropriate status code.

## Implementation Steps

1. Created and tested the Amazon Nova Micro model in Amazon Bedrock.
2. Created an IAM execution role for AWS Lambda.
3. Configured permissions to invoke the Nova Micro model.
4. Created the bedrock-nova-lambda function.
5. Integrated Amazon Bedrock with Lambda using Python and Boto3.
6. Configured the Lambda timeout.
7. Executed multiple test events to verify the application.

## Testing

The Lambda function was tested with different prompts:

| Test | Scenario | Result |
|---|---|---|
| Test 1 | Basic cloud computing summarization | Passed |
| Test 2 | AWS services technical summarization | Passed |
| Test 3 | One-sentence AI summarization | Passed |
| Initial test | Amazon Bedrock explanation | Passed |

All four tests returned HTTP status code 200.

## IAM Permissions

The Lambda execution role uses:

- AWSLambdaBasicExecutionRole
- BedrockNovaMicroInvokePolicy

The custom policy grants bedrock:InvokeModel permission for the Amazon Nova Micro foundation model in the us-east-1 region.

## Project Structure

text
bedrock-nova-lambda/
│
├── lambda_function.py
├── README.md
│
└── screenshots/
    ├── lambda-code.png
    ├── iam-permissions.png
    ├── bedrock-model.png
    ├── test-01-basic-summarization.png
    ├── test-02-aws-services-summarization.png
    └── test-03-one-sentence-summary.png


## How It Works

1. A user provides a text prompt through a Lambda test event.
2. AWS Lambda receives and processes the prompt.
3. Lambda invokes the Amazon Nova Micro model using Amazon Bedrock.
4. The model generates a response.
5. Lambda returns the generated response as JSON.

## Learning Outcomes

- Understanding generative AI and foundation models.
- Working with Amazon Bedrock.
- Integrating AWS Lambda with Amazon Bedrock.
- Using Boto3 to invoke foundation models.
- Configuring IAM roles and permissions.
- Testing and monitoring serverless applications.

## Future Enhancements

- Integrate Amazon API Gateway to expose an HTTP endpoint.
- Develop a simple web interface for text summarization.
- Add support for longer text inputs.
- Improve input validation and error handling.

## Author

Developed as a hands-on Generative AI and AWS serverless project.