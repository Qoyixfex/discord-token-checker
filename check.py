import urllib.request
import json

# Hacker-style banner for Qoyifex
banner = r"""
   ________   ___   __   __   ___   __  __  _____  __  __
  / __  /  / _ \ |  \ /  | / _ \ |  \/  ||_   _||  \/  |
 | |_/ /  | (_) || \ V / || (_) || |\/| |  | |  | |\/| |
  \___/    \___/ |_| \_/  \___/ |_|  |_|  |_|  |_|  |_|
  
                Qoyifex - Discord Token Checker
                Hacker Edition - For Testing Only
"""

print(banner)

# Prompt user to paste the token
token = input("Paste your Discord token: ").strip()

# Discord API endpoint to check token validity
url = "https://discord.com/api/v9/users/@me"

# Set up headers with the token
headers = {
    "Authorization": token,
    "Content-Type": "application/json"
}

try:
    # Create the request
    req = urllib.request.Request(url, headers=headers)
    
    # Send the request and get response
    with urllib.request.urlopen(req) as response:
        status = response.getcode()
        if status == 200:
            # Parse the response data
            data = json.loads(response.read().decode())
            print("\nToken is valid!")
            print(f"Associated User: {data['username']}#{data['discriminator']}")
            print(f"User ID: {data['id']}")
            print(f"Email Verified: {data['verified']}")
        elif status == 401:
            print("\nToken is invalid (Unauthorized).")
        else:
            print(f"\nToken check failed with status code: {status}")
except urllib.error.HTTPError as e:
    print(f"\nError checking token: {e.code} - {e.reason}")
except Exception as e:
    print(f"\nAn unexpected error occurred: {str(e)}")

print("\nNote: This is for testing your own tokens only. Using others' tokens without permission is against Discord's Terms of Service.")
