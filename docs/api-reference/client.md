# DotloopClient

The `DotloopClient` is the main entry point for the Dotloop Python API wrapper. It provides access to all Dotloop API endpoints through specialized client instances.

## Overview

The client uses a property-based approach where each API endpoint category is accessible through a dedicated client property. This design provides:

- **Organized API access**: Related endpoints are grouped together
- **Lazy initialization**: Client instances are created only when needed
- **Type safety**: Full type hints for all methods and parameters
- **Consistent interface**: All clients follow the same patterns

## Initialization

### Basic Usage

```python
from dotloop import DotloopClient

# Using environment variable DOTLOOP_API_KEY
client = DotloopClient()

# Or pass API key directly
client = DotloopClient(api_key="your_access_token")
```

### Advanced Configuration

```python
client = DotloopClient(
    api_key="your_access_token",
    base_url="https://api-gateway.dotloop.com/public/v2",
    timeout=30
)
```

## Constructor Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `api_key` | `Optional[str]` | `None` | API access token. If not provided, uses `DOTLOOP_API_KEY` environment variable |
| `base_url` | `Optional[str]` | `None` | Base URL for the API. Uses default Dotloop API URL if not provided |
| `timeout` | `int` | `30` | Request timeout in seconds |

## Client Properties

The `DotloopClient` provides access to the following specialized clients:

### Account Management
- **[`client.account`](account.md)** - Account information and management

### Profile Management  
- **[`client.profile`](profile.md)** - Profile creation, listing, and management

### Loop Management
- **[`client.loop`](loop.md)** - Loop (transaction) creation and management
- **[`client.loop_it`](loop-it.md)** - Simplified loop creation with templates
- **[`client.loop_detail`](../api-reference/loop.md)** - Detailed loop information and updates

### Contact Management
- **[`client.contact`](contact.md)** - Contact creation, listing, and management

### Document & File Management
- **[`client.document`](document.md)** - Document upload, download, and management
- **[`client.folder`](../api-reference/document.md)** - Folder creation and organization

### Participant Management
- **[`client.participant`](participant.md)** - Loop participant management

### Task Management
- **[`client.task`](task.md)** - Task lists and task management

### Activity Tracking
- **[`client.activity`](activity.md)** - Activity feeds and notifications

### Templates
- **[`client.template`](template.md)** - Loop template management

### Webhooks
- **[`client.webhook`](webhook.md)** - Webhook subscription management

## Quick Examples

### Account Information

```python
client = DotloopClient()

# Get current account details
account = client.account.get_account()
print(f"Account: {account['data']['firstName']} {account['data']['lastName']}")
```

### Creating a Real Estate Transaction

```python
from dotloop import TransactionType, LoopStatus, ParticipantRole

# Create a complete real estate transaction
loop = client.loop_it.create_loop(
    name="123 Main St - Purchase",
    transaction_type=TransactionType.PURCHASE_OFFER,
    status=LoopStatus.PRE_OFFER,
    profile_id=123,
    
    # Property details
    street_number="123",
    street_name="Main St",
    city="San Francisco",
    state="CA",
    zip_code="94105",
    
    # Participants
    participants=[
        {
            "fullName": "John Doe",
            "email": "john.doe@example.com",
            "role": ParticipantRole.BUYER.value
        }
    ]
)
```

### Managing Contacts

```python
# Create a new contact
contact = client.contact.create_contact(
    first_name="Jane",
    last_name="Smith",
    email="jane.smith@example.com",
    phone="+1 (555) 123-4567"
)

# List all contacts
contacts = client.contact.list_contacts()
```

### Working with Profiles and Loops

```python
# List profiles
profiles = client.profile.list_profiles()
profile_id = profiles['data'][0]['id']

# List loops for a profile
loops = client.loop.list_loops(
    profile_id=profile_id,
    batch_size=20,
    sort="updated:desc"
)

# Get detailed loop information
if loops['data']:
    loop_id = loops['data'][0]['id']
    details = client.loop_detail.get_loop_detail(
        profile_id=profile_id,
        loop_id=loop_id
    )
```

## Error Handling

All client methods can raise various exceptions. Always handle them appropriately:

```python
from dotloop import (
    DotloopClient,
    AuthenticationError,
    NotFoundError,
    ValidationError,
    RateLimitError
)

client = DotloopClient()

try:
    account = client.account.get_account()
    profiles = client.profile.list_profiles()
    
except AuthenticationError:
    print("Invalid or expired API token")
    
except NotFoundError:
    print("Resource not found")
    
except ValidationError as e:
    print(f"Invalid parameters: {e}")
    
except RateLimitError:
    print("Rate limit exceeded")
    
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Environment Variables

The client automatically reads configuration from environment variables:

```bash
# Required
DOTLOOP_API_KEY=your_access_token

# Optional
DOTLOOP_BASE_URL=https://api-gateway.dotloop.com/public/v2
DOTLOOP_TIMEOUT=30
```

## Best Practices

### 1. Use Environment Variables

Store your API key in environment variables rather than hardcoding:

```python
# Good
client = DotloopClient()  # Uses DOTLOOP_API_KEY

# Avoid
client = DotloopClient(api_key="hardcoded_token")
```

### 2. Reuse Client Instances

Create one client instance and reuse it throughout your application:

```python
# Good - single instance
client = DotloopClient()

def get_account_info():
    return client.account.get_account()

def list_profiles():
    return client.profile.list_profiles()

# Avoid - multiple instances
def get_account_info():
    client = DotloopClient()  # Creates new instance
    return client.account.get_account()
```

### 3. Handle Errors Gracefully

Always implement proper error handling:

```python
def safe_api_call():
    try:
        client = DotloopClient()
        return client.account.get_account()
    except AuthenticationError:
        # Handle auth errors
        return None
    except Exception as e:
        # Log error and handle gracefully
        logger.error(f"API call failed: {e}")
        return None
```

### 4. Use Type Hints

Take advantage of the full type safety:

```python
from typing import Dict, Any, Optional
from dotloop import DotloopClient

def get_user_account(api_key: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """Get account information with proper typing."""
    client = DotloopClient(api_key=api_key)
    try:
        return client.account.get_account()
    except Exception:
        return None
```

## Configuration Examples

### Development vs Production

```python
import os
from dotloop import DotloopClient

# Development configuration
if os.getenv("ENVIRONMENT") == "development":
    client = DotloopClient(
        api_key=os.getenv("DOTLOOP_DEV_API_KEY"),
        timeout=60  # Longer timeout for development
    )
else:
    # Production configuration
    client = DotloopClient(
        api_key=os.getenv("DOTLOOP_PROD_API_KEY"),
        timeout=30
    )
```

### Custom Configuration Class

```python
from dataclasses import dataclass
from typing import Optional
from dotloop import DotloopClient

@dataclass
class DotloopConfig:
    api_key: str
    base_url: Optional[str] = None
    timeout: int = 30
    
    @classmethod
    def from_env(cls) -> 'DotloopConfig':
        return cls(
            api_key=os.getenv("DOTLOOP_API_KEY"),
            base_url=os.getenv("DOTLOOP_BASE_URL"),
            timeout=int(os.getenv("DOTLOOP_TIMEOUT", 30))
        )

# Usage
config = DotloopConfig.from_env()
client = DotloopClient(
    api_key=config.api_key,
    base_url=config.base_url,
    timeout=config.timeout
)
```

## Testing

### Unit Testing

```python
import pytest
from unittest.mock import patch
from dotloop import DotloopClient

def test_client_initialization():
    """Test client initialization with different parameters."""
    # Test with API key
    client = DotloopClient(api_key="test_key")
    assert client._api_key == "test_key"
    
    # Test with custom timeout
    client = DotloopClient(timeout=60)
    assert client._timeout == 60

@patch.dict(os.environ, {"DOTLOOP_API_KEY": "env_key"})
def test_client_env_var():
    """Test client uses environment variable."""
    client = DotloopClient()
    # Client should use environment variable
    assert client.account._api_key == "env_key"
```

### Integration Testing

```python
import os
import pytest
from dotloop import DotloopClient

@pytest.mark.integration
def test_real_api_calls():
    """Test with real API (requires valid API key)."""
    api_key = os.getenv("DOTLOOP_API_KEY")
    if not api_key:
        pytest.skip("DOTLOOP_API_KEY not set")
    
    client = DotloopClient(api_key=api_key)
    
    # Test account endpoint
    account = client.account.get_account()
    assert "data" in account
    assert "firstName" in account["data"]
    
    # Test profiles endpoint
    profiles = client.profile.list_profiles()
    assert "data" in profiles
```

## Related Documentation

- [Authentication Guide](../getting-started/authentication.md)
- [Error Handling Guide](../guides/error-handling.md)
- [Individual Client References](account.md)
- [Common Use Cases](../guides/common-use-cases.md) 