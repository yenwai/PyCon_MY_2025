# no changes required for this script

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import JSONResponse
from datetime import datetime, timedelta
import jwt
import os
from dotenv import load_dotenv

app = FastAPI()

load_dotenv()

# === CONFIG ===
API_KEY = os.getenv("API_KEY")
DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN") # update your token in .env and you're good

# Load RSA private key (for signing JWTs)
with open("../jwt_private.pem", "r") as f: # jwt private key has been created for you, though you can also generate your own with openssl
    PRIVATE_KEY = f.read()

@app.get("/get_token")
def get_token(x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Unauthorized")

    payload = {
        "token": DISCORD_BOT_TOKEN,
        "exp": datetime.now() + timedelta(minutes=10),
    }
    encoded = jwt.encode(payload, PRIVATE_KEY, algorithm="RS256")
    return JSONResponse({"jwt": encoded})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)