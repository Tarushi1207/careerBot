# CareerBot

AI Resume Analyzer and Career Guidance Chatbot using IBM Watson, IBM App ID, Flask, and Docker.

## What This Project Does

- Lets a user paste resume text or upload a PDF.
- Extracts resume content and checks skills, sections, length, and career fit.
- Shows a resume score, missing sections, suggested skills, and career recommendation.
- Embeds IBM Watson Assistant as the career guidance chatbot.
- Uses IBM App ID for authentication when `REQUIRE_LOGIN=true`.
- Runs locally with Flask or inside Docker, and can be deployed to a cloud container service.

## Step 1: Run Without IBM Credentials

This proves the resume analyzer works before adding cloud services.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

Open `http://localhost:5000`.
If port 5000 is already used on your Mac, use `http://localhost:5001`.

## Step 2: Add IBM Watson Assistant

Use [watson-assistant/chatbot-build-guide.md](/Users/tarushimathur12/Documents/CareerBot/watson-assistant/chatbot-build-guide.md) to create the chatbot actions and responses.

1. Create an IBM Watson Assistant service on IBM Cloud.
2. Create an assistant and add actions/intents for career guidance.
3. Open `Integrations`.
4. Open `Web chat`.
5. Copy the values from the generated embed snippet:
   - `integrationID`
   - `region`
   - `serviceInstanceID`
6. Paste them into `.env`:

```bash
WATSON_INTEGRATION_ID=your-integration-id
WATSON_REGION=your-region
WATSON_SERVICE_INSTANCE_ID=your-service-instance-id
```

Restart Flask. The chat bubble should appear.

## Step 3: Add IBM App ID Authentication

1. Create an IBM App ID service on IBM Cloud.
2. Configure an identity provider such as Cloud Directory.
3. Create application credentials.
4. Copy:
   - client ID
   - client secret
   - discovery endpoint
5. In App ID, add redirect URLs:

```text
http://localhost:5000/auth/callback
https://your-deployed-domain/auth/callback
```

6. Update `.env`:

```bash
REQUIRE_LOGIN=true
APP_ID_CLIENT_ID=your-client-id
APP_ID_CLIENT_SECRET=your-client-secret
APP_ID_DISCOVERY_ENDPOINT=https://region.appid.cloud.ibm.com/oauth/v4/tenant-id/.well-known/openid-configuration
```

Restart Flask and visit `http://localhost:5000`.

## Step 4: Run With Docker

```bash
docker compose up --build
```

Open `http://localhost:5000`.
If port 5000 is already used on your Mac, use `http://localhost:5001`.

## Step 5: Deploy

Good beginner deployment choices:

- IBM Cloud Code Engine: best match for IBM + Docker.
- Render: simpler web dashboard, supports Docker.
- Railway/Fly.io: also works with Docker.

For this project, IBM Cloud Code Engine is the strongest final-year-project story because you can say the app is containerized and deployed on IBM Cloud.

## Viva-Friendly Explanation

This project does not claim to train a complex AI model. It uses structured resume analysis logic for reliable feedback, IBM Watson Assistant for conversational career guidance, IBM App ID for authentication, and Docker for portable deployment.
