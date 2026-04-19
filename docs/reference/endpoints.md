# API Endpoints Coverage

This document provides a comprehensive overview of all Dotloop API endpoints and their implementation status in the Python wrapper.

## Implementation Status

✅ **Implemented** - Fully implemented and tested  
🚧 **Partial** - Partially implemented  
❌ **Not Implemented** - Not yet implemented  

## Base Information

- **Base URL**: `https://api-gateway.dotloop.com/public/v2`
- **OAuth Host**: `https://auth.dotloop.com`
- **Authentication**: OAuth 2.0 Bearer tokens

## Authentication Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/oauth/authorize` | ✅ | `auth_client.get_authorization_url()` | Obtain user authorization code |
| POST | `/oauth/token` | ✅ | `auth_client.exchange_code_for_token()` | Exchange authorization code for token |
| POST | `/oauth/token` | ✅ | `auth_client.refresh_access_token()` | Refresh access token |
| POST | `/oauth/token/revoke` | ✅ | `auth_client.revoke_token()` | Revoke access or refresh token |

## Account Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/account` | ✅ | `client.account.get_account()` | Retrieve current account information |

## Profile Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/profile` | ✅ | `client.profile.list_profiles()` | List all profiles |
| GET | `/profile/{profile_id}` | ✅ | `client.profile.get_profile(profile_id)` | Get profile by ID |
| POST | `/profile` | ✅ | `client.profile.create_profile(...)` | Create a new profile |
| PATCH | `/profile/{profile_id}` | ✅ | `client.profile.update_profile(profile_id, ...)` | Update profile by ID |

## Loop-It Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| POST | `/loop-it?profile_id={profile_id}` | ✅ | `client.loop_it.create_loop(...)` | Create loop from template |

## Loop Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/profile/{profile_id}/loop` | ✅ | `client.loop.list_loops(profile_id, ...)` | List loops for profile |
| GET | `/profile/{profile_id}/loop/{loop_id}` | ✅ | `client.loop.get_loop(profile_id, loop_id)` | Get loop by ID |
| POST | `/profile/{profile_id}/loop` | ✅ | `client.loop.create_loop(profile_id, ...)` | Create a new loop |
| PATCH | `/profile/{profile_id}/loop/{loop_id}` | ✅ | `client.loop.update_loop(profile_id, loop_id, ...)` | Update loop by ID |

## Loop Detail Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/profile/{profile_id}/loop/{loop_id}/detail` | ✅ | `client.loop_detail.get_loop_detail(profile_id, loop_id)` | Get loop details |
| PATCH | `/profile/{profile_id}/loop/{loop_id}/detail` | ✅ | `client.loop_detail.update_loop_detail(profile_id, loop_id, ...)` | Update loop details |

## Loop Folder Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/profile/{profile_id}/loop/{loop_id}/folder` | ✅ | `client.folder.list_folders(profile_id, loop_id, include_documents=..., include_archived=...)` | List folders in loop |
| GET | `/profile/{profile_id}/loop/{loop_id}/folder/{folder_id}` | ✅ | `client.folder.get_folder(profile_id, loop_id, folder_id, include_documents=..., include_archived=...)` | Get folder by ID |
| POST | `/profile/{profile_id}/loop/{loop_id}/folder` | ✅ | `client.folder.create_folder(profile_id, loop_id, ...)` | Create a folder |
| PATCH | `/profile/{profile_id}/loop/{loop_id}/folder/{folder_id}` | ✅ | `client.folder.update_folder(profile_id, loop_id, folder_id, ...)` | Update folder by ID |

Notes:
- `list_folders()` and `get_folder()` support optional `include_documents` and `include_archived` query parameters.
- These query parameters are only sent when explicitly provided, so the default behavior remains unchanged.

## Loop Document Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/profile/{profile_id}/loop/{loop_id}/document` | ✅ | `client.document.list_documents(profile_id, loop_id)` | List documents in loop (legacy root; may 404) |
| GET | `/profile/{profile_id}/loop/{loop_id}/document/{document_id}` | ✅ | `client.document.get_document(profile_id, loop_id, document_id)` | Get document by ID (legacy root) |
| POST | `/profile/{profile_id}/loop/{loop_id}/document` | ✅ | `client.document.upload_document(profile_id, loop_id, ...)` | Upload a document (legacy root) |
| GET | `/profile/{profile_id}/loop/{loop_id}/folder/{folder_id}/document` | ✅ | `client.document.list_documents(profile_id, loop_id, folder_id=...)` | List documents in specific folder |
| GET | `/profile/{profile_id}/loop/{loop_id}/folder/{folder_id}/document/{document_id}` | ✅ | `client.document.get_document(profile_id, loop_id, document_id, folder_id=...)` | Get document in folder by ID |
| POST | `/profile/{profile_id}/loop/{loop_id}/folder/{folder_id}/document` | ✅ | `client.document.upload_document_to_folder(profile_id, loop_id, folder_id, ...)` | Upload a document to a folder |

Notes:
- `get_document()` remains the metadata method and uses the normal JSON `Accept` header.
- `download_document()` and `download_document_in_folder()` request the same document endpoint with `Accept: application/pdf` to fetch bytes directly.
- If a download request receives JSON with `data.downloadUrl`, the client follows that URL as a compatibility fallback.

## Loop Participant Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/profile/{profile_id}/loop/{loop_id}/participant` | ✅ | `client.participant.list_participants(profile_id, loop_id)` | List participants |
| GET | `/profile/{profile_id}/loop/{loop_id}/participant/{participant_id}` | ✅ | `client.participant.get_participant(profile_id, loop_id, participant_id)` | Get participant by ID |
| POST | `/profile/{profile_id}/loop/{loop_id}/participant` | ✅ | `client.participant.add_participant(profile_id, loop_id, ...)` | Add a participant |
| PATCH | `/profile/{profile_id}/loop/{loop_id}/participant/{participant_id}` | ✅ | `client.participant.update_participant(profile_id, loop_id, participant_id, ...)` | Update participant |
| DELETE | `/profile/{profile_id}/loop/{loop_id}/participant/{participant_id}` | ✅ | `client.participant.remove_participant(profile_id, loop_id, participant_id)` | Remove participant |

## Loop Task Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/profile/{profile_id}/loop/{loop_id}/tasklist` | ✅ | `client.task.list_task_lists(profile_id, loop_id)` | List task lists |
| GET | `/profile/{profile_id}/loop/{loop_id}/tasklist/{tasklist_id}` | ✅ | `client.task.get_task_list(profile_id, loop_id, tasklist_id)` | Get task list by ID |
| GET | `/profile/{profile_id}/loop/{loop_id}/tasklist/{tasklist_id}/task` | ✅ | `client.task.list_tasks(profile_id, loop_id, tasklist_id)` | List tasks in task list |
| GET | `/profile/{profile_id}/loop/{loop_id}/tasklist/{tasklist_id}/task/{task_id}` | ✅ | `client.task.get_task(profile_id, loop_id, tasklist_id, task_id)` | Get task by ID |

## Loop Activity Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/profile/{profile_id}/loop/{loop_id}/activity` | ✅ | `client.activity.list_loop_activity(profile_id, loop_id)` | List loop activity feed |

## Contact Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/contact` | ✅ | `client.contact.list_contacts()` | List all contacts |
| GET | `/contact/{contact_id}` | ✅ | `client.contact.get_contact(contact_id)` | Get contact by ID |
| POST | `/contact` | ✅ | `client.contact.create_contact(...)` | Create a new contact |
| PATCH | `/contact/{contact_id}` | ✅ | `client.contact.update_contact(contact_id, ...)` | Update contact by ID |
| DELETE | `/contact/{contact_id}` | ✅ | `client.contact.delete_contact(contact_id)` | Delete contact |

## Loop Template Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/profile/{profile_id}/loop-template` | ✅ | `client.template.list_loop_templates(profile_id)` | List loop templates |
| GET | `/profile/{profile_id}/loop-template/{template_id}` | ✅ | `client.template.get_loop_template(profile_id, template_id)` | Get template by ID |

## Webhook Subscription Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/subscription` | ✅ | `client.webhook.list_subscriptions()` | List webhook subscriptions |
| GET | `/subscription/{subscription_id}` | ✅ | `client.webhook.get_subscription(subscription_id)` | Get subscription by ID |
| POST | `/subscription` | ✅ | `client.webhook.create_subscription(...)` | Create webhook subscription |
| PATCH | `/subscription/{subscription_id}` | ✅ | `client.webhook.update_subscription(subscription_id, ...)` | Update subscription |
| DELETE | `/subscription/{subscription_id}` | ✅ | `client.webhook.delete_subscription(subscription_id)` | Delete subscription |

## Webhook Event Endpoints

| Method | Endpoint | Status | Client Method | Description |
|--------|----------|--------|---------------|-------------|
| GET | `/subscription/{subscription_id}/event` | ✅ | `client.webhook.list_events(subscription_id)` | List events for subscription |
| GET | `/subscription/{subscription_id}/event/{event_id}` | ✅ | `client.webhook.get_event(subscription_id, event_id)` | Get event by ID |

## Implementation Summary

### ✅ Fully Implemented (100%)

All major Dotloop API v2 endpoints are fully implemented in the Python wrapper:

- **Authentication**: Complete OAuth 2.0 flow support
- **Account Management**: Account information retrieval
- **Profile Management**: Full CRUD operations
- **Loop Management**: Complete loop lifecycle management
- **Loop-It**: Simplified loop creation with templates
- **Contact Management**: Full contact CRUD operations
- **Document Management**: Upload, download, and organization
- **Participant Management**: Complete participant lifecycle
- **Task Management**: Task list and task operations
- **Activity Tracking**: Activity feed access
- **Template Management**: Loop template operations
- **Webhook Management**: Complete webhook subscription management

### Coverage Statistics

- **Total Endpoints**: 42
- **Implemented**: 42 (100%)
- **Partial**: 0 (0%)
- **Not Implemented**: 0 (0%)

## Client Method Examples

### Basic Usage Pattern

```python
from dotloop import DotloopClient

# Initialize client
client = DotloopClient(api_key="your_api_key")

# Account operations
account = client.account.get_account()

# Profile operations
profiles = client.profile.list_profiles()
profile = client.profile.get_profile(profile_id=123)

# Loop operations
loops = client.loop.list_loops(profile_id=123)
loop = client.loop.get_loop(profile_id=123, loop_id=456)

# Contact operations
contacts = client.contact.list_contacts()
contact = client.contact.create_contact(
    first_name="John",
    last_name="Doe",
    email="john@example.com"
)

# Document operations
documents = client.document.list_documents(profile_id=123, loop_id=456)

# Participant operations
participants = client.participant.list_participants(profile_id=123, loop_id=456)

# Webhook operations
subscriptions = client.webhook.list_subscriptions()
```

### Advanced Usage with Error Handling

```python
from dotloop import DotloopClient
from dotloop.exceptions import (
    AuthenticationError,
    NotFoundError,
    ValidationError
)

client = DotloopClient()

try:
    # Create a complete transaction
    loop = client.loop_it.create_loop(
        name="123 Main St - Purchase",
        transaction_type="PURCHASE_OFFER",
        status="PRE_OFFER",
        profile_id=123,
        street_number="123",
        street_name="Main St",
        city="San Francisco",
        state="CA",
        zip_code="94105"
    )
    
    # Add participants
    participant = client.participant.add_participant(
        profile_id=123,
        loop_id=loop['data']['id'],
        full_name="John Doe",
        email="john@example.com",
        role="BUYER"
    )
    
except AuthenticationError:
    print("Authentication failed - check API key")
except ValidationError as e:
    print(f"Invalid parameters: {e}")
except NotFoundError:
    print("Resource not found")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Rate Limiting

The Dotloop API implements rate limiting. The wrapper handles rate limit responses and provides appropriate error information:

```python
from dotloop.exceptions import RateLimitError
import time

try:
    contacts = client.contact.list_contacts()
except RateLimitError as e:
    # Wait for the specified time before retrying
    retry_after = getattr(e, 'retry_after', 60)
    print(f"Rate limited. Waiting {retry_after} seconds...")
    time.sleep(retry_after)
    # Retry the request
    contacts = client.contact.list_contacts()
```

## Pagination

Many list endpoints support pagination:

```python
# Get all loops with pagination
all_loops = []
page = 1
batch_size = 50

while True:
    loops = client.loop.list_loops(
        profile_id=123,
        batch_number=page,
        batch_size=batch_size
    )
    
    all_loops.extend(loops['data'])
    
    # Check if there are more pages
    if len(loops['data']) < batch_size:
        break
    
    page += 1

print(f"Retrieved {len(all_loops)} total loops")
```

## Related Documentation

- [Client API Reference](../api-reference/client.md)
- [Authentication Guide](../getting-started/authentication.md)
- [Common Use Cases](../guides/common-use-cases.md)
- [Error Handling](../guides/error-handling.md) 