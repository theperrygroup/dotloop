# Authentication

The Dotloop API uses OAuth 2.0 for authentication. This guide covers how to set up authentication for the Dotloop Python wrapper.

## Overview

Dotloop uses OAuth 2.0 Bearer tokens for API authentication. You'll need to:

1. Register your application with Dotloop
2. Obtain an access token through the OAuth flow
3. Use the access token with the Python wrapper

## Getting API Access

### 1. Register Your Application

1. Visit the [Dotloop Developer Portal](https://dotloop.com/developers)
2. Create a new application
3. Note your `client_id` and `client_secret`
4. Set your redirect URI (e.g., `http://localhost:8080/callback`)

### 2. OAuth 2.0 Flow

The Dotloop wrapper includes an `AuthClient` to help with the OAuth flow:

```python
from dotloop import AuthClient

# Initialize auth client
auth_client = AuthClient(
    client_id="your_client_id",
    client_secret="your_client_secret",
    redirect_uri="http://localhost:8080/callback"
)

# Step 1: Get authorization URL
auth_url = auth_client.get_authorization_url(
    scopes=["account", "profile", "loop_it", "contact"]
)
print(f"Visit this URL to authorize: {auth_url}")

# Step 2: Exchange authorization code for access token
# (After user visits URL and you receive the code)
token_response = auth_client.exchange_code_for_token(
    authorization_code="received_auth_code"
)

access_token = token_response["access_token"]
refresh_token = token_response["refresh_token"]
```

## Using Access Tokens

### Method 1: Environment Variable (Recommended)

Set your access token as an environment variable:

```bash
export DOTLOOP_API_KEY="your_access_token"
```

Then initialize the client without parameters:

```python
from dotloop import DotloopClient

# Automatically uses DOTLOOP_API_KEY environment variable
client = DotloopClient()
```

### Method 2: Direct Parameter

Pass the access token directly:

```python
from dotloop import DotloopClient

client = DotloopClient(api_key="your_access_token")
```

### Method 3: Configuration File

Create a configuration file:

```python
# config.py
import os
from dotenv import load_dotenv

load_dotenv()

class DotloopConfig:
    API_KEY = os.getenv("DOTLOOP_API_KEY")
    BASE_URL = "https://api-gateway.dotloop.com/public/v2"

# main.py
from dotloop import DotloopClient
from config import DotloopConfig

client = DotloopClient(
    api_key=DotloopConfig.API_KEY,
    base_url=DotloopConfig.BASE_URL
)
```

## Token Management

### Refresh Tokens

Access tokens expire, so you'll need to refresh them:

```python
from dotloop import AuthClient

auth_client = AuthClient(
    client_id="your_client_id",
    client_secret="your_client_secret"
)

# Refresh the access token
new_token_response = auth_client.refresh_access_token(
    refresh_token="your_refresh_token"
)

new_access_token = new_token_response["access_token"]
new_refresh_token = new_token_response["refresh_token"]
```

### Token Storage

For production applications, store tokens securely:

```python
import json
import os
from datetime import datetime, timedelta

class TokenManager:
    def __init__(self, token_file="tokens.json"):
        self.token_file = token_file
        self.tokens = self.load_tokens()
    
    def load_tokens(self):
        """Load tokens from file."""
        if os.path.exists(self.token_file):
            with open(self.token_file, 'r') as f:
                return json.load(f)
        return {}
    
    def save_tokens(self, tokens):
        """Save tokens to file."""
        self.tokens = tokens
        with open(self.token_file, 'w') as f:
            json.dump(tokens, f)
    
    def get_valid_token(self, auth_client):
        """Get a valid access token, refreshing if necessary."""
        if not self.tokens:
            raise ValueError("No tokens available")
        
        # Check if token is expired (assuming 1 hour expiry)
        token_time = datetime.fromisoformat(self.tokens.get('created_at', ''))
        if datetime.now() - token_time > timedelta(hours=1):
            # Refresh token
            new_tokens = auth_client.refresh_access_token(
                self.tokens['refresh_token']
            )
            new_tokens['created_at'] = datetime.now().isoformat()
            self.save_tokens(new_tokens)
        
        return self.tokens['access_token']

# Usage
token_manager = TokenManager()
auth_client = AuthClient(client_id="...", client_secret="...")

try:
    access_token = token_manager.get_valid_token(auth_client)
    client = DotloopClient(api_key=access_token)
except ValueError:
    # Need to go through OAuth flow
    print("Please complete OAuth flow first")
```

## Complete OAuth Example

Here's a complete example using Flask for the OAuth callback:

```python
from flask import Flask, request, redirect, session
from dotloop import AuthClient, DotloopClient

app = Flask(__name__)
app.secret_key = "your_secret_key"

auth_client = AuthClient(
    client_id="your_client_id",
    client_secret="your_client_secret",
    redirect_uri="http://localhost:5000/callback"
)

@app.route("/")
def index():
    if "access_token" in session:
        return "Already authenticated! <a href='/account'>View Account</a>"
    
    auth_url = auth_client.get_authorization_url(
        scopes=["account", "profile", "loop_it", "contact"]
    )
    return f'<a href="{auth_url}">Login with Dotloop</a>'

@app.route("/callback")
def callback():
    code = request.args.get("code")
    if not code:
        return "Authorization failed", 400
    
    try:
        token_response = auth_client.exchange_code_for_token(code)
        session["access_token"] = token_response["access_token"]
        session["refresh_token"] = token_response["refresh_token"]
        return redirect("/account")
    except Exception as e:
        return f"Token exchange failed: {e}", 400

@app.route("/account")
def account():
    if "access_token" not in session:
        return redirect("/")
    
    client = DotloopClient(api_key=session["access_token"])
    try:
        account_data = client.account.get_account()
        return f"Hello, {account_data['data']['firstName']}!"
    except Exception as e:
        return f"API call failed: {e}", 400

if __name__ == "__main__":
    app.run(debug=True)
```

## Scopes

Dotloop uses scopes to control access to different parts of the API:

| Scope | Description |
|-------|-------------|
| `account` | Access to account information |
| `profile` | Access to profile management |
| `loop_it` | Access to loop creation and management |
| `contact` | Access to contact management |
| `webhook` | Access to webhook management |

Request only the scopes you need:

```python
auth_url = auth_client.get_authorization_url(
    scopes=["account", "profile", "loop_it"]
)
```

## Security Best Practices

### 1. Secure Token Storage

- Never store tokens in plain text
- Use environment variables or secure key management
- Encrypt tokens at rest in production

### 2. Token Rotation

- Implement automatic token refresh
- Handle token expiration gracefully
- Log authentication events

### 3. Environment Separation

```python
# Development
DOTLOOP_API_KEY=dev_token_here
DOTLOOP_BASE_URL=https://api-gateway.dotloop.com/public/v2

# Production
DOTLOOP_API_KEY=prod_token_here
DOTLOOP_BASE_URL=https://api-gateway.dotloop.com/public/v2
```

### 4. Error Handling

```python
from dotloop import DotloopClient, AuthenticationError

client = DotloopClient(api_key="your_token")

try:
    account = client.account.get_account()
except AuthenticationError:
    # Token is invalid or expired
    print("Please re-authenticate")
    # Trigger OAuth flow
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Testing Authentication

### Unit Tests

```python
import pytest
from dotloop import DotloopClient, AuthenticationError

def test_client_with_valid_token():
    client = DotloopClient(api_key="valid_token")
    assert client._api_key == "valid_token"

def test_client_with_invalid_token():
    client = DotloopClient(api_key="invalid_token")
    with pytest.raises(AuthenticationError):
        client.account.get_account()
```

### Integration Tests

```python
import os
import pytest
from dotloop import DotloopClient

@pytest.mark.integration
def test_real_api_call():
    """Test with real API token (requires DOTLOOP_API_KEY env var)."""
    api_key = os.getenv("DOTLOOP_API_KEY")
    if not api_key:
        pytest.skip("DOTLOOP_API_KEY not set")
    
    client = DotloopClient(api_key=api_key)
    account = client.account.get_account()
    assert "data" in account
```

## Troubleshooting

### Common Issues

#### Invalid Client Credentials
```
Error: invalid_client
```
- Verify your `client_id` and `client_secret`
- Check that your application is properly registered

#### Invalid Redirect URI
```
Error: redirect_uri_mismatch
```
- Ensure the redirect URI matches exactly what's registered
- Include the protocol (http/https)

#### Expired Token
```
Error: 401 Unauthorized
```
- Refresh your access token
- Re-authenticate if refresh token is also expired

#### Invalid Scope
```
Error: invalid_scope
```
- Check that requested scopes are valid
- Ensure your application has permission for the requested scopes

## Next Steps

After setting up authentication:

1. [Follow the quick start guide](quickstart.md)
2. [Learn about error handling](../guides/error-handling.md)
3. [Explore the API reference](../api-reference/client.md) 