# Configuration

This guide covers how to configure the Dotloop Python API wrapper for different environments and use cases.

## Environment Variables

The wrapper supports several environment variables for configuration:

### Required Variables

```bash
# API authentication
DOTLOOP_API_KEY=your_access_token_here
```

### Optional Variables

```bash
# API configuration
DOTLOOP_BASE_URL=https://api-gateway.dotloop.com/public/v2
DOTLOOP_TIMEOUT=30

# OAuth configuration (for authentication flows)
DOTLOOP_CLIENT_ID=your_client_id
DOTLOOP_CLIENT_SECRET=your_client_secret
DOTLOOP_REDIRECT_URI=http://localhost:8080/callback

# Logging configuration
DOTLOOP_LOG_LEVEL=INFO
DOTLOOP_LOG_FORMAT=%(asctime)s - %(name)s - %(levelname)s - %(message)s
```

## Configuration Files

### Using .env Files

Create a `.env` file in your project root:

```bash
# .env
DOTLOOP_API_KEY=your_access_token
DOTLOOP_BASE_URL=https://api-gateway.dotloop.com/public/v2
DOTLOOP_TIMEOUT=30
```

Load it in your application:

```python
from dotenv import load_dotenv
from dotloop import DotloopClient

# Load environment variables
load_dotenv()

# Initialize client (will use environment variables)
client = DotloopClient()
```

### Configuration Class

Create a centralized configuration class:

```python
import os
from dataclasses import dataclass
from typing import Optional

@dataclass
class DotloopConfig:
    """Configuration for Dotloop API client."""
    
    # API Configuration
    api_key: str
    base_url: str = "https://api-gateway.dotloop.com/public/v2"
    timeout: int = 30
    
    # OAuth Configuration
    client_id: Optional[str] = None
    client_secret: Optional[str] = None
    redirect_uri: Optional[str] = None
    
    # Logging Configuration
    log_level: str = "INFO"
    log_format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    @classmethod
    def from_env(cls) -> 'DotloopConfig':
        """Create configuration from environment variables."""
        return cls(
            api_key=os.getenv("DOTLOOP_API_KEY"),
            base_url=os.getenv("DOTLOOP_BASE_URL", cls.base_url),
            timeout=int(os.getenv("DOTLOOP_TIMEOUT", cls.timeout)),
            client_id=os.getenv("DOTLOOP_CLIENT_ID"),
            client_secret=os.getenv("DOTLOOP_CLIENT_SECRET"),
            redirect_uri=os.getenv("DOTLOOP_REDIRECT_URI"),
            log_level=os.getenv("DOTLOOP_LOG_LEVEL", cls.log_level),
            log_format=os.getenv("DOTLOOP_LOG_FORMAT", cls.log_format)
        )
    
    @classmethod
    def from_file(cls, config_file: str) -> 'DotloopConfig':
        """Create configuration from JSON file."""
        import json
        
        with open(config_file, 'r') as f:
            config_data = json.load(f)
        
        return cls(**config_data)
    
    def validate(self) -> None:
        """Validate configuration."""
        if not self.api_key:
            raise ValueError("API key is required")
        
        if self.timeout <= 0:
            raise ValueError("Timeout must be positive")
        
        if not self.base_url:
            raise ValueError("Base URL is required")

# Usage
config = DotloopConfig.from_env()
config.validate()

client = DotloopClient(
    api_key=config.api_key,
    base_url=config.base_url,
    timeout=config.timeout
)
```

### JSON Configuration File

Create a `config.json` file:

```json
{
    "api_key": "your_access_token",
    "base_url": "https://api-gateway.dotloop.com/public/v2",
    "timeout": 30,
    "client_id": "your_client_id",
    "client_secret": "your_client_secret",
    "redirect_uri": "http://localhost:8080/callback",
    "log_level": "INFO"
}
```

Load it in your application:

```python
import json
from dotloop import DotloopClient

# Load configuration
with open('config.json', 'r') as f:
    config = json.load(f)

client = DotloopClient(
    api_key=config['api_key'],
    base_url=config['base_url'],
    timeout=config['timeout']
)
```

## Environment-Specific Configuration

### Development Environment

```python
# config/development.py
import os

class DevelopmentConfig:
    API_KEY = os.getenv("DOTLOOP_DEV_API_KEY")
    BASE_URL = "https://api-gateway.dotloop.com/public/v2"
    TIMEOUT = 60  # Longer timeout for development
    DEBUG = True
    LOG_LEVEL = "DEBUG"
```

### Production Environment

```python
# config/production.py
import os

class ProductionConfig:
    API_KEY = os.getenv("DOTLOOP_PROD_API_KEY")
    BASE_URL = "https://api-gateway.dotloop.com/public/v2"
    TIMEOUT = 30
    DEBUG = False
    LOG_LEVEL = "WARNING"
```

### Configuration Factory

```python
# config/__init__.py
import os
from .development import DevelopmentConfig
from .production import ProductionConfig

def get_config():
    """Get configuration based on environment."""
    env = os.getenv("ENVIRONMENT", "development").lower()
    
    if env == "production":
        return ProductionConfig()
    else:
        return DevelopmentConfig()

# Usage
from config import get_config
from dotloop import DotloopClient

config = get_config()
client = DotloopClient(
    api_key=config.API_KEY,
    base_url=config.BASE_URL,
    timeout=config.TIMEOUT
)
```

## Logging Configuration

### Basic Logging Setup

```python
import logging
from dotloop import DotloopClient

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('dotloop.log'),
        logging.StreamHandler()
    ]
)

# Create logger
logger = logging.getLogger(__name__)

# Initialize client
client = DotloopClient()

# Log API calls
try:
    account = client.account.get_account()
    logger.info(f"Retrieved account: {account['data']['firstName']}")
except Exception as e:
    logger.error(f"Failed to get account: {e}")
```

### Advanced Logging Configuration

```python
import logging
import logging.config
from typing import Dict, Any

def setup_logging(config: Dict[str, Any]) -> None:
    """Set up logging configuration."""
    
    logging_config = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'standard': {
                'format': config.get('log_format', 
                    '%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            },
            'detailed': {
                'format': '%(asctime)s - %(name)s - %(levelname)s - %(module)s - %(funcName)s - %(message)s'
            }
        },
        'handlers': {
            'console': {
                'class': 'logging.StreamHandler',
                'level': config.get('log_level', 'INFO'),
                'formatter': 'standard',
                'stream': 'ext://sys.stdout'
            },
            'file': {
                'class': 'logging.FileHandler',
                'level': 'DEBUG',
                'formatter': 'detailed',
                'filename': 'dotloop.log',
                'mode': 'a'
            }
        },
        'loggers': {
            'dotloop': {
                'level': config.get('log_level', 'INFO'),
                'handlers': ['console', 'file'],
                'propagate': False
            }
        },
        'root': {
            'level': 'WARNING',
            'handlers': ['console']
        }
    }
    
    logging.config.dictConfig(logging_config)

# Usage
config = {
    'log_level': 'DEBUG',
    'log_format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
}

setup_logging(config)
logger = logging.getLogger('dotloop')
```

## Client Configuration Options

### Timeout Configuration

```python
from dotloop import DotloopClient

# Short timeout for quick operations
quick_client = DotloopClient(timeout=10)

# Long timeout for file uploads
upload_client = DotloopClient(timeout=120)

# Custom timeout per operation
client = DotloopClient(timeout=30)

# Override timeout for specific calls (if supported)
try:
    # This would require custom implementation
    account = client.account.get_account(timeout=60)
except Exception as e:
    print(f"Request failed: {e}")
```

### Retry Configuration

```python
import time
from typing import Callable, Any
from dotloop import DotloopClient
from dotloop.exceptions import RateLimitError, ServerError

class RetryConfig:
    def __init__(
        self,
        max_retries: int = 3,
        backoff_factor: float = 1.0,
        retry_on: tuple = (RateLimitError, ServerError)
    ):
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor
        self.retry_on = retry_on

def with_retry(config: RetryConfig):
    """Decorator to add retry logic to client methods."""
    def decorator(func: Callable) -> Callable:
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None
            
            for attempt in range(config.max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except config.retry_on as e:
                    last_exception = e
                    if attempt == config.max_retries:
                        raise
                    
                    wait_time = config.backoff_factor * (2 ** attempt)
                    time.sleep(wait_time)
            
            raise last_exception
        return wrapper
    return decorator

# Usage
retry_config = RetryConfig(max_retries=3, backoff_factor=1.0)

@with_retry(retry_config)
def get_account_with_retry(client):
    return client.account.get_account()

client = DotloopClient()
account = get_account_with_retry(client)
```

## Testing Configuration

### Test Configuration

```python
# config/test.py
class TestConfig:
    API_KEY = "test_api_key"
    BASE_URL = "https://api-gateway.dotloop.com/public/v2"
    TIMEOUT = 30
    DEBUG = True
    LOG_LEVEL = "DEBUG"
    
    # Test-specific settings
    USE_MOCK_RESPONSES = True
    MOCK_DATA_DIR = "tests/mock_data"
```

### Mock Configuration for Testing

```python
import responses
from dotloop import DotloopClient

class MockDotloopClient:
    """Mock client for testing."""
    
    def __init__(self):
        self.client = DotloopClient(api_key="test_key")
    
    @responses.activate
    def mock_get_account(self, account_data: dict):
        """Mock account endpoint."""
        responses.add(
            responses.GET,
            "https://api-gateway.dotloop.com/public/v2/account",
            json={"data": account_data},
            status=200
        )
        
        return self.client.account.get_account()

# Usage in tests
def test_account_retrieval():
    mock_client = MockDotloopClient()
    
    account_data = {
        "id": 123,
        "firstName": "John",
        "lastName": "Doe",
        "email": "john.doe@example.com"
    }
    
    result = mock_client.mock_get_account(account_data)
    assert result["data"]["firstName"] == "John"
```

## Configuration Validation

### Validation Functions

```python
import re
from typing import Optional

def validate_api_key(api_key: str) -> bool:
    """Validate API key format."""
    if not api_key:
        return False
    
    # Basic validation - adjust based on actual format
    return len(api_key) >= 20 and api_key.isalnum()

def validate_url(url: str) -> bool:
    """Validate URL format."""
    url_pattern = re.compile(
        r'^https?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    
    return url_pattern.match(url) is not None

def validate_timeout(timeout: int) -> bool:
    """Validate timeout value."""
    return isinstance(timeout, int) and 1 <= timeout <= 300

class ConfigValidator:
    """Configuration validator."""
    
    @staticmethod
    def validate_config(config: dict) -> list:
        """Validate configuration and return list of errors."""
        errors = []
        
        # Validate API key
        api_key = config.get('api_key')
        if not validate_api_key(api_key):
            errors.append("Invalid API key format")
        
        # Validate base URL
        base_url = config.get('base_url')
        if base_url and not validate_url(base_url):
            errors.append("Invalid base URL format")
        
        # Validate timeout
        timeout = config.get('timeout')
        if timeout is not None and not validate_timeout(timeout):
            errors.append("Timeout must be between 1 and 300 seconds")
        
        return errors

# Usage
config = {
    'api_key': 'your_api_key',
    'base_url': 'https://api-gateway.dotloop.com/public/v2',
    'timeout': 30
}

validator = ConfigValidator()
errors = validator.validate_config(config)

if errors:
    print("Configuration errors:")
    for error in errors:
        print(f"  - {error}")
else:
    print("Configuration is valid")
```

## Configuration Best Practices

### 1. Use Environment Variables for Secrets

```python
# Good - using environment variables
import os
api_key = os.getenv("DOTLOOP_API_KEY")

# Avoid - hardcoding secrets
api_key = "your_actual_api_key_here"  # Don't do this
```

### 2. Separate Configuration by Environment

```python
# config.py
import os

class Config:
    """Base configuration."""
    API_KEY = os.getenv("DOTLOOP_API_KEY")
    BASE_URL = "https://api-gateway.dotloop.com/public/v2"
    TIMEOUT = 30

class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    LOG_LEVEL = "DEBUG"
    TIMEOUT = 60

class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    LOG_LEVEL = "WARNING"
    TIMEOUT = 30

class TestingConfig(Config):
    """Testing configuration."""
    API_KEY = "test_key"
    DEBUG = True
    LOG_LEVEL = "DEBUG"
```

### 3. Validate Configuration on Startup

```python
def initialize_app():
    """Initialize application with validated configuration."""
    try:
        config = DotloopConfig.from_env()
        config.validate()
        
        client = DotloopClient(
            api_key=config.api_key,
            base_url=config.base_url,
            timeout=config.timeout
        )
        
        # Test connection
        account = client.account.get_account()
        print(f"Connected as: {account['data']['firstName']}")
        
        return client
        
    except Exception as e:
        print(f"Failed to initialize: {e}")
        raise

# Usage
client = initialize_app()
```

### 4. Use Configuration Files for Complex Settings

```yaml
# config.yaml
dotloop:
  api:
    key: ${DOTLOOP_API_KEY}
    base_url: "https://api-gateway.dotloop.com/public/v2"
    timeout: 30
  
  oauth:
    client_id: ${DOTLOOP_CLIENT_ID}
    client_secret: ${DOTLOOP_CLIENT_SECRET}
    redirect_uri: "http://localhost:8080/callback"
  
  logging:
    level: "INFO"
    format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
  retry:
    max_attempts: 3
    backoff_factor: 1.0
```

```python
import yaml
import os
from string import Template

def load_yaml_config(config_file: str) -> dict:
    """Load YAML configuration with environment variable substitution."""
    with open(config_file, 'r') as f:
        content = f.read()
    
    # Substitute environment variables
    template = Template(content)
    content = template.safe_substitute(os.environ)
    
    return yaml.safe_load(content)

# Usage
config = load_yaml_config('config.yaml')
dotloop_config = config['dotloop']

client = DotloopClient(
    api_key=dotloop_config['api']['key'],
    base_url=dotloop_config['api']['base_url'],
    timeout=dotloop_config['api']['timeout']
)
```

## Related Documentation

- [Installation Guide](installation.md)
- [Authentication Guide](authentication.md)
- [Quick Start Guide](quickstart.md)
- [Error Handling](../guides/error-handling.md) 