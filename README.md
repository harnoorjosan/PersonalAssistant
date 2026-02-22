# Personal Call Assistant

A CLI tool that makes phone calls on your behalf using Twilio. Type a number and a message, and it will call the recipient and read your message aloud.

## How it works

1. You enter a phone number and message in the terminal
2. The app calls the number via Twilio
3. When the recipient picks up, your message is read aloud using text-to-speech

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure credentials

Copy `.env.example` to `.env` and fill in your credentials:

```
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1xxxxxxxxxx
```

- Get your Twilio credentials at [twilio.com/console](https://twilio.com/console)
- Get a Twilio phone number under **Phone Numbers → Manage → Buy a number**

> **Note:** On a free Twilio trial, you can only call verified numbers. Add recipients at **Phone Numbers → Verified Caller IDs** in the Twilio Console.

### 3. Run

```bash
python main.py
```

## Usage

```
Format: +1xxxxxxxxxx | your message here
Example: +14031234567 | I'll be 20 minutes late, please start without me
```

The app will show you the number and message before dialing and ask for confirmation.
