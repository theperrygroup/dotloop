# Dotloop Python API Wrapper Documentation

Welcome to the comprehensive documentation for the Dotloop Python API wrapper. This library provides a complete, type-safe interface to the Dotloop API v2 for real estate transaction management and document handling.

## Quick Navigation

### Getting Started
- [Installation & Setup](getting-started/installation.md)
- [Authentication](getting-started/authentication.md)
- [Quick Start Guide](getting-started/quickstart.md)
- [Configuration](getting-started/configuration.md)

### API Reference
- [Client Overview](api-reference/client.md)
- [Account Management](api-reference/account.md)
- [Profile Management](api-reference/profile.md)
- [Loop Management](api-reference/loop.md)
- [Loop-It (Simplified Creation)](api-reference/loop-it.md)
- [Contact Management](api-reference/contact.md)
- [Document Management](api-reference/document.md)
- [Participant Management](api-reference/participant.md)
- [Task Management](api-reference/task.md)
- [Activity Tracking](api-reference/activity.md)
- [Template Management](api-reference/template.md)
- [Webhook Management](api-reference/webhook.md)
- [Authentication](api-reference/auth.md)

### Guides & Examples
- [Common Use Cases](guides/common-use-cases.md)
- [Error Handling](guides/error-handling.md)
- [Best Practices](guides/best-practices.md)
- [Real Estate Workflows](guides/workflows.md)
- [Testing Your Integration](guides/testing.md)

### Reference
- [Enums & Constants](reference/enums.md)
- [Exceptions](reference/exceptions.md)
- [Type Definitions](reference/types.md)
- [API Endpoints Coverage](reference/endpoints.md)

### Development
- [Contributing](development/contributing.md)
- [Development Setup](development/setup.md)
- [Testing](development/testing.md)
- [Release Process](development/releases.md)

## Overview

The Dotloop Python API wrapper provides:

- **Complete API Coverage**: All Dotloop API v2 endpoints implemented
- **Type Safety**: Full type hints and Pydantic validation
- **Easy to Use**: Intuitive client interface with method chaining
- **Error Handling**: Comprehensive exception handling with detailed error messages
- **Well Documented**: Extensive docstrings and examples
- **Testing**: 100% test coverage with pytest

## Key Features

### 🏠 Real Estate Focused
Built specifically for real estate professionals, with support for:
- Property transactions (purchase, sale, listing)
- Document management and sharing
- Participant coordination (buyers, sellers, agents)
- Task and workflow management
- Activity tracking and notifications

### 🔒 Secure & Reliable
- OAuth 2.0 authentication
- Comprehensive error handling
- Rate limiting support
- Type-safe operations

### 🚀 Developer Friendly
- Intuitive API design
- Comprehensive documentation
- Full test coverage
- IDE support with type hints

## Quick Example

```python
from dotloop import DotloopClient, TransactionType, LoopStatus

# Initialize client
client = DotloopClient(api_key="your_api_key")

# Create a new real estate transaction
loop = client.loop_it.create_loop(
    name="123 Main St - Purchase",
    transaction_type=TransactionType.PURCHASE_OFFER,
    status=LoopStatus.PRE_OFFER,
    profile_id=123,
    street_number="123",
    street_name="Main St",
    city="San Francisco",
    state="CA",
    zip_code="94105"
)

print(f"Created loop: {loop['data']['loopUrl']}")
```

## Support

- **Documentation**: This comprehensive guide
- **API Reference**: [Official Dotloop API Documentation](https://dotloop.github.io/public-api/)
- **Issues**: [GitHub Issues](https://github.com/theperrygroup/dotloop/issues)
- **Email**: dev@theperry.group

## License

This project is licensed under the MIT License - see the [LICENSE](../LICENSE) file for details.




```{toctree}
:maxdepth: 2
:hidden:

getting-started/installation
getting-started/authentication
getting-started/quickstart
getting-started/configuration

api-reference/client
api-reference/account
api-reference/profile
api-reference/loop
api-reference/loop-it
api-reference/contact
api-reference/document
api-reference/participant
api-reference/task
api-reference/activity
api-reference/template
api-reference/webhook

guides/common-use-cases
guides/error-handling
guides/best-practices
guides/workflows
guides/testing

reference/enums
reference/exceptions
reference/types
reference/endpoints

development/contributing
development/setup
development/testing
development/releases
```
