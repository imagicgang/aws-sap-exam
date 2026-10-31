# AWS SAP Study Desk — Stack and Deployment Guide

Last checked: 2026-10-25 (Asia/Bangkok). This guide describes the existing deployment; CloudFront is global, while regional resources are in `ap-southeast-7` (Thailand).

## Current architecture

```text
Browser (Mac / iPhone)
        |
        v
CloudFront: https://d8mgftt04xvfe.cloudfront.net/  [E1F9QAF5ZWW6W8]
   |-- default behavior --> S3 static website bucket: aws-sap-wntp-v1
   `-- /api/* -----------> API Gateway HTTP API: pvfjguwaag
                              |-- JWT authorizer --> Cognito User Pool
                              `-- Lambda integration
                                    Lambda: aws-sap-wntp-v1-session
                                      |-- GET/PUT/DELETE /api/session --> DynamoDB
                                      `-- POST /api/ask ----------------> OpenAI Responses API

DynamoDB table: aws-sap-wntp-v1-sessions (on-demand, partition key userId)
Cognito User Pool: ap-southeast-7_ryZClB53o
Cognito app client: 5nt6b6mu4k31460emrq40js53i
Cognito hosted domain: sap-c02-study-301431061500.auth.ap-southeast-7.amazoncognito.com
```

The same Cognito account must be signed in on both devices for session sync. Browser local storage remains device-specific until the app successfully reads/writes the remote DynamoDB session.

### Latest known status

- CloudFront serves the static frontend and forwards `/api/*` to API Gateway. The API behavior forwards viewer headers, including `Authorization`, and disables caching.
- API Gateway has JWT-protected routes `GET`, `PUT`, and `DELETE /api/session`, plus `POST /api/ask`.
- Lambda runs `provided.al2023` on `arm64`. Its deployment ZIP must contain an executable file named `bootstrap` at the ZIP root. A previous package did not, causing `Runtime.InvalidEntrypoint`; the corrected package was uploaded and a Lambda AI smoke request returned HTTP 200.
- Lambda environment has `TABLE_NAME`, `OPENAI_API_KEY`, and `OPENAI_MODEL=gpt-6-luna`. The secret is not in Git or the static frontend.
- The last count-only check found no DynamoDB session records before the user retried CloudFront. After the Lambda repair, the real Mac/iPhone sign-in and session transfer still need to be confirmed in the browser.
- **CloudFormation caveat:** `back-end/template.yaml` currently declares only `TABLE_NAME` in Lambda environment variables. Updating the stack from this template can remove the manually configured `OPENAI_API_KEY` and `OPENAI_MODEL`. Re-add them in Lambda Configuration → Environment variables after a stack update, or update the template/deployment process to manage them safely.

## Prerequisites and safeguards

- Use only AWS CLI profile `imagicgang` and region `ap-southeast-7` for regional services. CloudFront commands use the global CloudFront API but still use that profile.
- Confirm the identity before changing AWS:

```sh
aws sts get-caller-identity --profile imagicgang
```

- Never put the OpenAI key in this file, Git, the frontend, a command pasted into chat, or build output. Local `.env` is ignored by Git. Set the Lambda key through the AWS Lambda environment configuration and do not print it in command output.
- The S3 bucket and CloudFront distribution already exist; do not create a second distribution or bucket for this deployment.

## Deploy the Go Lambda/API stack

From the repository root, package the Linux ARM64 executable with the required root filename:

```sh
mkdir -p /tmp/aws-sap-wntp-v1-deploy
cd back-end
GOOS=linux GOARCH=arm64 CGO_ENABLED=0 go build -o /tmp/aws-sap-wntp-v1-deploy/bootstrap .
cd /tmp/aws-sap-wntp-v1-deploy
zip -j -FS session-api.zip bootstrap
unzip -l session-api.zip
```

The ZIP listing must show exactly a root entry named `bootstrap`. Upload it to the existing bucket/key used by the template:

```sh
aws s3 cp /tmp/aws-sap-wntp-v1-deploy/session-api.zip \
  s3://aws-sap-wntp-v1/deploy/session-api.zip \
  --profile imagicgang --region ap-southeast-7
```

Deploy the existing CloudFormation stack. Keep the current site URL, Cognito prefix, bucket, and Lambda object key:

```sh
cd /Users/thanapon/Documents/Working/personal/aws-sap-exam
aws cloudformation deploy \
  --stack-name aws-sap-wntp-v1-session \
  --template-file back-end/template.yaml \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides \
    SiteUrl=https://d8mgftt04xvfe.cloudfront.net \
    CognitoDomainPrefix=sap-c02-study-301431061500 \
    LambdaCodeBucket=aws-sap-wntp-v1 \
    LambdaCodeKey=deploy/session-api.zip \
  --profile imagicgang --region ap-southeast-7
```

After stack deployment, verify the function is `Active` and `LastUpdateStatus` is `Successful`. Then restore `OPENAI_API_KEY` and `OPENAI_MODEL` in the Lambda environment if CloudFormation removed them. Preserve `TABLE_NAME=aws-sap-wntp-v1-sessions`.

## Build and deploy the static frontend

Build from the repository root. The build must include `auth-config.json` with the existing Cognito hosted domain and app client ID; this file contains public client configuration only, never the OpenAI key.

```sh
COGNITO_DOMAIN=https://sap-c02-study-301431061500.auth.ap-southeast-7.amazoncognito.com \
COGNITO_CLIENT_ID=5nt6b6mu4k31460emrq40js53i \
python3 front-end/tools/build_static.py
```

The helper builds the static output under `front-end/dist/`. Confirm that directory contains `index.html`, `auth-config.json`, `app.js`, `auth.js`, `styles.css`, and `data/questions.json`, then upload to the bucket root:

```sh
aws s3 sync front-end/dist/ s3://aws-sap-wntp-v1/ \
  --delete --exclude "deploy/*" \
  --profile imagicgang --region ap-southeast-7
```

Invalidate cached frontend files after a static release:

```sh
aws cloudfront create-invalidation \
  --distribution-id E1F9QAF5ZWW6W8 \
  --paths '/*' --profile imagicgang
```

Do not invalidate CloudFront for a Lambda-only environment change; API responses are configured not to cache.

## Local development

1. Serve the frontend from `front-end/` on port 4173:

```sh
cd front-end
python3 -m http.server 4173 --bind 127.0.0.1
```

2. Create `back-end/.env` from `.env.example` if it does not already exist. Set `OPENAI_API_KEY` and optionally `OPENAI_MODEL=gpt-6-luna`. Do not overwrite an existing `.env`.
3. Start the Go API from `back-end/` on port 8080:

```sh
cd back-end
go run .
```

4. Open `http://127.0.0.1:4173/?q=3`. The local AI chat calls the backend at port 8080. Local browser sessions do not sync with other devices.

## Verify after deployment

- Open `https://d8mgftt04xvfe.cloudfront.net/?q=3` and sign in with the same Cognito account on each device.
- Ask a follow-up question and confirm the AI returns an answer. The API requires a valid Cognito access token; an unauthenticated request returning `401` is expected.
- Answer or navigate to a question, wait for the save status to say `บันทึกและ sync แล้ว`, then refresh the other device to check the shared session.
- The first device to sync while DynamoDB has no record seeds the cloud session. If both devices have different local-only progress, choose which device to sync first; the current frontend loads the existing cloud session over local progress on the second device.
