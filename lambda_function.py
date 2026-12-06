import json
import boto3

bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

def lambda_handler(event, context):
    try:
        prompt = event.get("prompt", "Hello, Amazon Nova!")

        response = bedrock.invoke_model(
            modelId="amazon.nova-micro-v1:0",
            body=json.dumps({
                "schemaVersion": "messages-v1",
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {"text": prompt}
                        ]
                    }
                ],
                "inferenceConfig": {
                    "max_new_tokens": 500,
                    "temperature": 0.7
                }
            })
        )

        result = json.loads(
            response["body"].read()
        )

        answer = result["output"]["message"]["content"][0]["text"]

        return {
            "statusCode": 200,
            "body": json.dumps({
                "response": answer
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }