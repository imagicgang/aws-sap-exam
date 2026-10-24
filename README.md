# SAP-C02 Practice Desk

This repository contains the 529-question AWS Certified Solutions Architect Professional practice desk, a static front end in `front-end/`, and a Go session API in `back-end/`.

## Run locally

Start the static site from `front-end/`:

```sh
cd front-end
python3 -m http.server 4173
```

Open [http://localhost:4173](http://localhost:4173). A question can be opened with a URL such as `http://localhost:4173/?q=3`.

Start the Go API health endpoint with `cd back-end && go run .`; it exposes `GET /health` on port 8080. The deployed API uses Cognito JWT authentication and stores one session per account in DynamoDB. Log in from each device to sync progress; without login, progress remains local to the browser.

## Source data

`exam-banks.md` contains the source question bank. `front-end/data/questions.json` contains the site data and translations. The parser and static build helper are in `front-end/tools/`.

## AWS deployment

The production stack is in `back-end/template.yaml` and is designed for `ap-southeast-7`. The static site is served from the existing S3 bucket and CloudFront distribution. CloudFront routes `/api/*` to the HTTP API. Cognito uses the CloudFront hostname for its hosted sign-in callback. The Lambda package is uploaded to the same private bucket before the CloudFormation stack is deployed.
