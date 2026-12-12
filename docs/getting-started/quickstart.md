# Quick Start Guide

This guide will get you up and running with the Dotloop Python API wrapper in just a few minutes.

## Prerequisites

- Python 3.10 or higher
- Dotloop API access token
- Basic familiarity with Python

## Installation

```bash
pip install dotloop
```

## Basic Setup

### 1. Set Your API Key

```bash
export DOTLOOP_API_KEY="your_access_token_here"
```

### 2. Initialize the Client

```python
from dotloop import DotloopClient

# Initialize client (uses DOTLOOP_API_KEY environment variable)
client = DotloopClient()

# Or pass the API key directly
client = DotloopClient(api_key="your_access_token")
```

### 3. Test Your Connection

```python
# Get your account information
account = client.account.get_account()
print(f"Hello, {account['data']['firstName']} {account['data']['lastName']}!")
```

## Your First Real Estate Transaction

Let's create a complete real estate transaction with property details and participants:

```python
from dotloop import DotloopClient, TransactionType, LoopStatus, ParticipantRole

# Initialize client
client = DotloopClient()

# Create a new loop (transaction)
loop = client.loop_it.create_loop(
    name="123 Main Street - Purchase",
    transaction_type=TransactionType.PURCHASE_OFFER,
    status=LoopStatus.PRE_OFFER,
    profile_id=123,  # Your profile ID
    
    # Property information
    street_number="123",
    street_name="Main Street",
    city="San Francisco",
    state="CA",
    zip_code="94105",
    
    # Participants
    participants=[
        {
            "fullName": "John Doe",
            "email": "john.doe@example.com",
            "role": ParticipantRole.BUYER.value
        },
        {
            "fullName": "Jane Smith",
            "email": "jane.smith@realty.com",
            "role": ParticipantRole.BUYING_AGENT.value
        }
    ]
)

print(f"Created loop: {loop['data']['loopUrl']}")
print(f"Loop ID: {loop['data']['id']}")
```

## Common Operations

### Working with Profiles

```python
# List all profiles
profiles = client.profile.list_profiles()
for profile in profiles['data']:
    print(f"Profile: {profile['name']} (ID: {profile['id']})")

# Get a specific profile
profile_id = profiles['data'][0]['id']
profile = client.profile.get_profile(profile_id)
print(f"Profile details: {profile['data']['name']}")
```

### Managing Contacts

```python
# Create a new contact
contact = client.contact.create_contact(
    first_name="Alice",
    last_name="Johnson",
    email="alice.johnson@example.com",
    phone="+1 (555) 123-4567"
)
print(f"Created contact: {contact['data']['id']}")

# List all contacts
contacts = client.contact.list_contacts()
for contact in contacts['data']:
    print(f"Contact: {contact['firstName']} {contact['lastName']}")

# Update a contact
updated_contact = client.contact.update_contact(
    contact_id=contact['data']['id'],
    company="Johnson Realty Group"
)
```

### Working with Loops

```python
# List loops for a profile
loops = client.loop.list_loops(
    profile_id=profile_id,
    batch_size=10,
    sort="updated:desc"
)

for loop in loops['data']:
    print(f"Loop: {loop['name']} - Status: {loop['status']}")

# Get loop details
if loops['data']:
    loop_id = loops['data'][0]['id']
    loop_details = client.loop_detail.get_loop_detail(
        profile_id=profile_id,
        loop_id=loop_id
    )
    print(f"Loop details: {loop_details['data']}")
```

### Managing Participants

```python
# Add a participant to an existing loop
participant = client.participant.add_participant(
    profile_id=profile_id,
    loop_id=loop_id,
    full_name="Bob Wilson",
    email="bob.wilson@example.com",
    role=ParticipantRole.SELLER
)

# List all participants
participants = client.participant.list_participants(
    profile_id=profile_id,
    loop_id=loop_id
)

for participant in participants['data']:
    print(f"Participant: {participant['fullName']} - Role: {participant['role']}")
```

### Document Management

```python
# List documents in a loop
documents = client.document.list_documents(
    profile_id=profile_id,
    loop_id=loop_id
)

for document in documents['data']:
    print(f"Document: {document['name']} - Size: {document.get('size', 'Unknown')}")

# Upload a document
with open("contract.pdf", "rb") as file:
    document = client.document.upload_document(
        profile_id=profile_id,
        loop_id=loop_id,
        file=file,
        name="Purchase Contract"
    )
    print(f"Uploaded document: {document['data']['id']}")
```

## Error Handling

Always handle potential errors in your code:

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
    # Your API calls here
    account = client.account.get_account()
    print(f"Account: {account['data']['firstName']}")
    
except AuthenticationError:
    print("Authentication failed. Check your API key.")
    
except NotFoundError:
    print("Resource not found.")
    
except ValidationError as e:
    print(f"Validation error: {e}")
    
except RateLimitError:
    print("Rate limit exceeded. Please wait before making more requests.")
    
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Using Enums

The wrapper provides enums for common values to avoid typos:

```python
from dotloop import (
    TransactionType,
    LoopStatus,
    ParticipantRole,
    SortDirection
)

# Transaction types
print(TransactionType.PURCHASE_OFFER)  # "PURCHASE_OFFER"
print(TransactionType.LISTING_FOR_SALE)  # "LISTING_FOR_SALE"

# Loop statuses
print(LoopStatus.PRE_OFFER)  # "PRE_OFFER"
print(LoopStatus.UNDER_CONTRACT)  # "UNDER_CONTRACT"

# Participant roles
print(ParticipantRole.BUYER)  # "BUYER"
print(ParticipantRole.LISTING_AGENT)  # "LISTING_AGENT"

# Use in API calls
loop = client.loop_it.create_loop(
    name="Property Transaction",
    transaction_type=TransactionType.PURCHASE_OFFER,
    status=LoopStatus.PRE_OFFER,
    # ... other parameters
)
```

## Configuration Options

### Custom Base URL

```python
client = DotloopClient(
    api_key="your_token",
    base_url="https://api-gateway.dotloop.com/public/v2"
)
```

### Request Timeout

```python
client = DotloopClient(
    api_key="your_token",
    timeout=30  # 30 seconds timeout
)
```

### Using Environment Variables

Create a `.env` file:

```bash
DOTLOOP_API_KEY=your_access_token
DOTLOOP_BASE_URL=https://api-gateway.dotloop.com/public/v2
DOTLOOP_TIMEOUT=30
```

Then load in your code:

```python
import os
from dotenv import load_dotenv
from dotloop import DotloopClient

load_dotenv()

client = DotloopClient(
    api_key=os.getenv("DOTLOOP_API_KEY"),
    base_url=os.getenv("DOTLOOP_BASE_URL"),
    timeout=int(os.getenv("DOTLOOP_TIMEOUT", 30))
)
```

## Complete Example: Real Estate Workflow

Here's a complete example that demonstrates a typical real estate workflow:

```python
from dotloop import (
    DotloopClient,
    TransactionType,
    LoopStatus,
    ParticipantRole,
    AuthenticationError
)

def main():
    try:
        # Initialize client
        client = DotloopClient()
        
        # Get account info
        account = client.account.get_account()
        print(f"Logged in as: {account['data']['firstName']} {account['data']['lastName']}")
        
        # Get first profile
        profiles = client.profile.list_profiles()
        if not profiles['data']:
            print("No profiles found")
            return
        
        profile_id = profiles['data'][0]['id']
        print(f"Using profile: {profiles['data'][0]['name']}")
        
        # Create a new contact (buyer)
        buyer_contact = client.contact.create_contact(
            first_name="John",
            last_name="Doe",
            email="john.doe@example.com",
            phone="+1 (555) 123-4567"
        )
        print(f"Created buyer contact: {buyer_contact['data']['id']}")
        
        # Create a new loop
        loop = client.loop_it.create_loop(
            name="456 Oak Avenue - Purchase",
            transaction_type=TransactionType.PURCHASE_OFFER,
            status=LoopStatus.PRE_OFFER,
            profile_id=profile_id,
            
            # Property details
            street_number="456",
            street_name="Oak Avenue",
            city="Los Angeles",
            state="CA",
            zip_code="90210",
            
            # Participants
            participants=[
                {
                    "fullName": "John Doe",
                    "email": "john.doe@example.com",
                    "role": ParticipantRole.BUYER.value
                }
            ]
        )
        
        loop_id = loop['data']['id']
        print(f"Created loop: {loop['data']['name']} (ID: {loop_id})")
        print(f"Loop URL: {loop['data']['loopUrl']}")
        
        # Add another participant (listing agent)
        agent = client.participant.add_participant(
            profile_id=profile_id,
            loop_id=loop_id,
            full_name="Jane Smith",
            email="jane.smith@realty.com",
            role=ParticipantRole.LISTING_AGENT
        )
        print(f"Added listing agent: {agent['data']['fullName']}")
        
        # Get loop activity
        activities = client.activity.list_loop_activity(
            profile_id=profile_id,
            loop_id=loop_id
        )
        print(f"Loop has {len(activities['data'])} activities")
        
        # List all participants
        participants = client.participant.list_participants(
            profile_id=profile_id,
            loop_id=loop_id
        )
        print("\nParticipants:")
        for participant in participants['data']:
            print(f"  - {participant['fullName']} ({participant['role']})")
        
        print("\nWorkflow completed successfully!")
        
    except AuthenticationError:
        print("Authentication failed. Please check your API key.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
```

## Next Steps

Now that you've completed the quick start:

1. **Explore the API Reference**: Learn about all available methods in the [API Reference](../api-reference/client.md)
2. **Read the Guides**: Check out [Common Use Cases](../guides/common-use-cases.md) for more examples
3. **Error Handling**: Learn about [Error Handling](../guides/error-handling.md) best practices
4. **Real Estate Workflows**: Explore [Real Estate Workflows](../guides/workflows.md) for industry-specific examples

## Getting Help

- **Documentation**: Browse the complete documentation
- **Examples**: Check the `examples/` directory in the repository
- **Issues**: Report bugs or request features on [GitHub Issues](https://github.com/theperrygroup/dotloop/issues)
- **Support**: Contact dev@theperry.group for additional support 