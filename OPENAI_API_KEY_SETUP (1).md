# OpenAI API Key Setup Guide

## Current Status
✅ OpenAI API key configuration added to `backend/.env`
⚠️ Currently using placeholder - needs your actual API key

## How to Get Your OpenAI API Key

### Step 1: Sign Up / Login to OpenAI
1. Go to https://platform.openai.com/
2. Sign up for an account or login if you already have one

### Step 2: Create an API Key
1. Navigate to https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Give it a name (e.g., "Community Issues Platform")
4. Copy the key (it starts with `sk-`)
5. **IMPORTANT**: Save it somewhere safe - you won't be able to see it again!

### Step 3: Add the Key to Your Project

**Option 1: Edit the .env file directly**
1. Open `backend/.env` in a text editor
2. Find the line: `OPENAI_API_KEY=sk-placeholder-replace-with-your-actual-openai-api-key`
3. Replace the placeholder with your actual key:
   ```
   OPENAI_API_KEY=sk-proj-abc123xyz...your-actual-key
   ```
4. Save the file

**Option 2: Use environment variable (temporary)**
```bash
# Windows CMD
set OPENAI_API_KEY=sk-proj-abc123xyz...your-actual-key

# Windows PowerShell
$env:OPENAI_API_KEY="sk-proj-abc123xyz...your-actual-key"
```

### Step 4: Restart the Backend
After adding your API key, restart the backend to apply changes:

```bash
docker-compose -f docker-compose-minimal.yml restart backend
```

Or stop and start again:
```bash
docker-compose -f docker-compose-minimal.yml down
docker-compose -f docker-compose-minimal.yml up -d
```

## Testing the Voice Transcription

Once you've added your API key and restarted:

1. Go to http://localhost:3000
2. Login with: `user5292@example.com` / `Password123!`
3. Click "Report Issue"
4. Click the 🎤 microphone button
5. Speak your issue description
6. Click ⏹️ to stop recording
7. Wait for transcription - you should now see your actual spoken words!

## Pricing Information

OpenAI Whisper API pricing (as of 2024):
- **$0.006 per minute** of audio transcribed
- Very affordable for testing and small-scale use
- Example: 100 minutes of audio = $0.60

## Troubleshooting

### "OpenAI API key not configured" message still appears
- Make sure you saved the .env file
- Restart the backend container
- Check that the key starts with `sk-`

### "Invalid API key" error
- Verify the key is correct (no extra spaces)
- Check that the key is active in your OpenAI dashboard
- Make sure you have credits/billing set up in OpenAI

### Transcription fails
- Check your OpenAI account has available credits
- Verify your API key has the correct permissions
- Check backend logs: `docker-compose -f docker-compose-minimal.yml logs backend`

## Security Notes

⚠️ **IMPORTANT SECURITY REMINDERS**:
1. Never commit your API key to Git
2. The `.env` file is already in `.gitignore`
3. Don't share your API key publicly
4. Rotate your key if it's ever exposed
5. Set usage limits in OpenAI dashboard to prevent unexpected charges

## Current Configuration

File: `backend/.env`
```
OPENAI_API_KEY=sk-placeholder-replace-with-your-actual-openai-api-key
```

Replace the placeholder with your actual key from https://platform.openai.com/api-keys

---

**Next Steps**: Get your API key from OpenAI, add it to the .env file, restart the backend, and test!
