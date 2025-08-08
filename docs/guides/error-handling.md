# Error Handling

The Dotloop Python wrapper provides comprehensive error handling with specific exception types for different error conditions. This guide covers how to handle errors effectively in your applications.

## Exception Hierarchy

The wrapper defines a hierarchy of exceptions that inherit from a base `DotloopError`:

```python
from dotloop.exceptions import (
    DotloopError,           # Base exception
    AuthenticationError,    # 401 Unauthorized
    AuthorizationError,     # 403 Forbidden  
    ValidationError,        # 400 Bad Request
    NotFoundError,          # 404 Not Found
    RateLimitError,         # 429 Too Many Requests
    RedirectError,          # 3xx Redirect
    ServerError,            # 5xx Server Error
)
```

## Exception Types

### DotloopError (Base Exception)

The base exception for all Dotloop API errors.

```python
from dotloop import DotloopClient
from dotloop.exceptions import DotloopError

client = DotloopClient()

try:
    account = client.account.get_account()
except DotloopError as e:
    print(f"Dotloop API error: {e}")
    print(f"Status code: {e.status_code}")
    print(f"Response: {e.response}")
```

### AuthenticationError (401)

Raised when authentication fails due to invalid or expired tokens.

```python
from dotloop.exceptions import AuthenticationError

try:
    account = client.account.get_account()
except AuthenticationError:
    print("Authentication failed. Please check your API key or refresh your token.")
    # Trigger re-authentication flow
    redirect_to_login()
```

### AuthorizationError (403)

Raised when the authenticated user doesn't have permission to access a resource.

```python
from dotloop.exceptions import AuthorizationError

try:
    profile = client.profile.get_profile(profile_id=999)
except AuthorizationError:
    print("You don't have permission to access this profile.")
    # Handle permission denied
```

### ValidationError (400)

Raised when request parameters are invalid or missing.

```python
from dotloop.exceptions import ValidationError

try:
    contact = client.contact.create_contact(
        first_name="",  # Invalid: empty name
        email="invalid-email"  # Invalid: bad email format
    )
except ValidationError as e:
    print(f"Validation failed: {e}")
    # Handle validation errors
    if "email" in str(e):
        print("Please provide a valid email address")
```

### NotFoundError (404)

Raised when a requested resource doesn't exist.

```python
from dotloop.exceptions import NotFoundError

try:
    loop = client.loop.get_loop(profile_id=123, loop_id=999999)
except NotFoundError:
    print("Loop not found. It may have been deleted or you may not have access.")
    # Handle missing resource
```

### RateLimitError (429)

Raised when API rate limits are exceeded.

```python
from dotloop.exceptions import RateLimitError
import time

try:
    contacts = client.contact.list_contacts()
except RateLimitError as e:
    print("Rate limit exceeded. Waiting before retry...")
    # Check for Retry-After header
    retry_after = getattr(e, 'retry_after', 60)
    time.sleep(retry_after)
    # Retry the request
    contacts = client.contact.list_contacts()
```

### ServerError (5xx)

Raised when the server encounters an internal error.

```python
from dotloop.exceptions import ServerError

try:
    account = client.account.get_account()
except ServerError:
    print("Server error. Please try again later.")
    # Implement retry logic or fallback
```

## Comprehensive Error Handling

### Basic Pattern

```python
from dotloop import DotloopClient
from dotloop.exceptions import (
    AuthenticationError,
    AuthorizationError,
    ValidationError,
    NotFoundError,
    RateLimitError,
    ServerError,
    DotloopError
)

def safe_api_call():
    client = DotloopClient()
    
    try:
        # Your API calls here
        account = client.account.get_account()
        return account
        
    except AuthenticationError:
        print("Authentication failed - please re-authenticate")
        return None
        
    except AuthorizationError:
        print("Access denied - insufficient permissions")
        return None
        
    except ValidationError as e:
        print(f"Invalid request parameters: {e}")
        return None
        
    except NotFoundError:
        print("Resource not found")
        return None
        
    except RateLimitError:
        print("Rate limit exceeded - please wait")
        return None
        
    except ServerError:
        print("Server error - please try again later")
        return None
        
    except DotloopError as e:
        print(f"Unexpected Dotloop API error: {e}")
        return None
        
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None
```

### Advanced Error Handling with Retry Logic

```python
import time
import logging
from typing import Optional, Dict, Any, Callable
from dotloop import DotloopClient
from dotloop.exceptions import RateLimitError, ServerError, DotloopError

logger = logging.getLogger(__name__)

class DotloopAPIHandler:
    def __init__(self, client: DotloopClient, max_retries: int = 3):
        self.client = client
        self.max_retries = max_retries
    
    def call_with_retry(
        self, 
        func: Callable, 
        *args, 
        **kwargs
    ) -> Optional[Dict[str, Any]]:
        """Call API function with automatic retry logic."""
        
        for attempt in range(self.max_retries + 1):
            try:
                return func(*args, **kwargs)
                
            except RateLimitError as e:
                if attempt == self.max_retries:
                    logger.error("Max retries exceeded for rate limit")
                    raise
                
                # Wait based on Retry-After header or exponential backoff
                wait_time = getattr(e, 'retry_after', 2 ** attempt)
                logger.warning(f"Rate limited. Waiting {wait_time}s before retry {attempt + 1}")
                time.sleep(wait_time)
                
            except ServerError as e:
                if attempt == self.max_retries:
                    logger.error("Max retries exceeded for server error")
                    raise
                
                # Exponential backoff for server errors
                wait_time = 2 ** attempt
                logger.warning(f"Server error. Retrying in {wait_time}s (attempt {attempt + 1})")
                time.sleep(wait_time)
                
            except (AuthenticationError, AuthorizationError, ValidationError, NotFoundError):
                # Don't retry these errors
                raise
                
            except DotloopError as e:
                logger.error(f"Dotloop API error: {e}")
                raise
                
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                raise
        
        return None

# Usage
client = DotloopClient()
handler = DotloopAPIHandler(client)

# Automatically retry on rate limits and server errors
account = handler.call_with_retry(client.account.get_account)
```

## Error Context and Debugging

### Accessing Error Details

```python
from dotloop.exceptions import DotloopError

try:
    contact = client.contact.create_contact(
        first_name="John",
        email="invalid-email"
    )
except DotloopError as e:
    print(f"Error message: {e}")
    print(f"Status code: {e.status_code}")
    print(f"Response body: {e.response}")
    
    # Log full error details for debugging
    logger.error(
        f"API call failed: {e}",
        extra={
            "status_code": e.status_code,
            "response": e.response,
            "endpoint": "create_contact"
        }
    )
```

### Custom Error Handler

```python
import logging
from typing import Optional, Dict, Any
from dotloop.exceptions import DotloopError

class ErrorHandler:
    def __init__(self, logger: Optional[logging.Logger] = None):
        self.logger = logger or logging.getLogger(__name__)
    
    def handle_error(self, error: Exception, context: str = "") -> Optional[Dict[str, Any]]:
        """Handle and log errors with context."""
        
        if isinstance(error, AuthenticationError):
            self.logger.warning(f"Authentication failed in {context}")
            return {"error": "auth_failed", "retry": False}
            
        elif isinstance(error, ValidationError):
            self.logger.warning(f"Validation error in {context}: {error}")
            return {"error": "validation_failed", "retry": False, "message": str(error)}
            
        elif isinstance(error, RateLimitError):
            self.logger.warning(f"Rate limited in {context}")
            return {"error": "rate_limited", "retry": True, "wait": getattr(error, 'retry_after', 60)}
            
        elif isinstance(error, ServerError):
            self.logger.error(f"Server error in {context}: {error}")
            return {"error": "server_error", "retry": True, "wait": 30}
            
        elif isinstance(error, DotloopError):
            self.logger.error(f"Dotloop API error in {context}: {error}")
            return {"error": "api_error", "retry": False}
            
        else:
            self.logger.error(f"Unexpected error in {context}: {error}")
            return {"error": "unexpected", "retry": False}

# Usage
error_handler = ErrorHandler()

try:
    account = client.account.get_account()
except Exception as e:
    error_info = error_handler.handle_error(e, "get_account")
    if error_info["retry"]:
        # Implement retry logic
        pass
```

## Validation Error Handling

### Field-Specific Validation

```python
from dotloop.exceptions import ValidationError

def create_contact_with_validation(client, contact_data):
    """Create contact with detailed validation error handling."""
    
    try:
        return client.contact.create_contact(**contact_data)
        
    except ValidationError as e:
        error_message = str(e).lower()
        
        if "email" in error_message:
            raise ValueError("Invalid email address format")
        elif "phone" in error_message:
            raise ValueError("Invalid phone number format")
        elif "first_name" in error_message or "last_name" in error_message:
            raise ValueError("Name fields cannot be empty")
        else:
            raise ValueError(f"Validation failed: {e}")

# Usage with user-friendly error messages
try:
    contact = create_contact_with_validation(client, {
        "first_name": "John",
        "last_name": "Doe",
        "email": "invalid-email",
        "phone": "555-1234"
    })
except ValueError as e:
    print(f"Please fix the following: {e}")
```

## Async Error Handling

If you're using the wrapper in an async context:

```python
import asyncio
from typing import Optional, Dict, Any
from dotloop import DotloopClient
from dotloop.exceptions import DotloopError, RateLimitError

async def async_api_call_with_retry(
    client: DotloopClient,
    func_name: str,
    *args,
    **kwargs
) -> Optional[Dict[str, Any]]:
    """Async wrapper for API calls with retry logic."""
    
    max_retries = 3
    
    for attempt in range(max_retries + 1):
        try:
            # Get the function from client
            func = getattr(client.account, func_name)
            return func(*args, **kwargs)
            
        except RateLimitError as e:
            if attempt == max_retries:
                raise
            
            wait_time = getattr(e, 'retry_after', 2 ** attempt)
            await asyncio.sleep(wait_time)
            
        except DotloopError:
            raise
    
    return None

# Usage
async def main():
    client = DotloopClient()
    try:
        account = await async_api_call_with_retry(client, 'get_account')
        print(f"Account: {account}")
    except DotloopError as e:
        print(f"API error: {e}")

# Run async function
asyncio.run(main())
```

## Testing Error Handling

### Unit Tests for Error Scenarios

```python
import pytest
import responses
from dotloop import DotloopClient
from dotloop.exceptions import (
    AuthenticationError,
    ValidationError,
    NotFoundError,
    RateLimitError
)

class TestErrorHandling:
    def setup_method(self):
        self.client = DotloopClient(api_key="test_key")
    
    @responses.activate
    def test_authentication_error(self):
        """Test handling of authentication errors."""
        responses.add(
            responses.GET,
            "https://api-gateway.dotloop.com/public/v2/account",
            status=401,
            json={"error": "Unauthorized"}
        )
        
        with pytest.raises(AuthenticationError):
            self.client.account.get_account()
    
    @responses.activate
    def test_validation_error(self):
        """Test handling of validation errors."""
        responses.add(
            responses.POST,
            "https://api-gateway.dotloop.com/public/v2/contact",
            status=400,
            json={"error": "Invalid email format"}
        )
        
        with pytest.raises(ValidationError) as exc_info:
            self.client.contact.create_contact(
                first_name="John",
                email="invalid-email"
            )
        
        assert "email" in str(exc_info.value)
    
    @responses.activate
    def test_rate_limit_error(self):
        """Test handling of rate limit errors."""
        responses.add(
            responses.GET,
            "https://api-gateway.dotloop.com/public/v2/account",
            status=429,
            headers={"Retry-After": "60"},
            json={"error": "Rate limit exceeded"}
        )
        
        with pytest.raises(RateLimitError) as exc_info:
            self.client.account.get_account()
        
        assert exc_info.value.retry_after == 60
```

## Best Practices

### 1. Always Handle Specific Exceptions

```python
# Good - specific exception handling
try:
    account = client.account.get_account()
except AuthenticationError:
    # Handle auth specifically
    redirect_to_login()
except ValidationError as e:
    # Handle validation specifically
    show_validation_errors(e)

# Avoid - catching all exceptions
try:
    account = client.account.get_account()
except Exception:
    # Too broad - loses error context
    print("Something went wrong")
```

### 2. Log Errors with Context

```python
import logging

logger = logging.getLogger(__name__)

try:
    loop = client.loop.get_loop(profile_id=profile_id, loop_id=loop_id)
except NotFoundError:
    logger.warning(
        f"Loop not found: profile_id={profile_id}, loop_id={loop_id}",
        extra={"profile_id": profile_id, "loop_id": loop_id}
    )
except DotloopError as e:
    logger.error(
        f"API error getting loop: {e}",
        extra={
            "profile_id": profile_id,
            "loop_id": loop_id,
            "status_code": e.status_code
        }
    )
```

### 3. Implement Circuit Breaker Pattern

```python
import time
from typing import Optional

class CircuitBreaker:
    def __init__(self, failure_threshold: int = 5, timeout: int = 60):
        self.failure_threshold = failure_threshold
        self.timeout = timeout
        self.failure_count = 0
        self.last_failure_time: Optional[float] = None
        self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN
    
    def call(self, func, *args, **kwargs):
        if self.state == "OPEN":
            if time.time() - self.last_failure_time > self.timeout:
                self.state = "HALF_OPEN"
            else:
                raise Exception("Circuit breaker is OPEN")
        
        try:
            result = func(*args, **kwargs)
            self.on_success()
            return result
        except Exception as e:
            self.on_failure()
            raise
    
    def on_success(self):
        self.failure_count = 0
        self.state = "CLOSED"
    
    def on_failure(self):
        self.failure_count += 1
        self.last_failure_time = time.time()
        
        if self.failure_count >= self.failure_threshold:
            self.state = "OPEN"

# Usage
circuit_breaker = CircuitBreaker()

try:
    account = circuit_breaker.call(client.account.get_account)
except Exception as e:
    print(f"Circuit breaker prevented call or API failed: {e}")
```

### 4. Graceful Degradation

```python
def get_account_with_fallback(client):
    """Get account with graceful degradation."""
    try:
        return client.account.get_account()
    except AuthenticationError:
        # Return cached data or default
        return get_cached_account()
    except (RateLimitError, ServerError):
        # Return partial data
        return {"data": {"firstName": "Unknown", "lastName": "User"}}
    except Exception:
        # Return minimal fallback
        return {"data": {"firstName": "Guest", "lastName": ""}}
```

## Related Documentation

- [Authentication Guide](../getting-started/authentication.md)
- [API Reference](../api-reference/client.md)
- [Best Practices](best-practices.md)
- [Testing Guide](testing.md) 