# Enums & Constants

The Dotloop Python wrapper provides several enums to ensure type safety and prevent typos when working with API parameters. This reference documents all available enums and their values.

## Overview

Enums are used throughout the wrapper to represent fixed sets of values that the Dotloop API accepts. Using enums provides:

- **Type Safety**: IDE autocompletion and type checking
- **Error Prevention**: Prevents typos in string values
- **Documentation**: Clear indication of valid values
- **Consistency**: Standardized values across the codebase

## Import Statement

```python
from dotloop import (
    TransactionType,
    LoopStatus,
    ParticipantRole,
    SortDirection,
    ProfileType,
    LoopSortCategory,
    WebhookEventType,
    WebhookTargetType,
    SUPPORTED_WEBHOOK_EVENT_TYPES_BY_TARGET,
)
```

## TransactionType

Represents the type of real estate transaction.

```python
from dotloop import TransactionType

# Available values
TransactionType.PURCHASE_OFFER     # "PURCHASE_OFFER"
TransactionType.LISTING_FOR_SALE   # "LISTING_FOR_SALE"
TransactionType.PURCHASED          # "PURCHASED"
TransactionType.SOLD               # "SOLD"
TransactionType.LEASE              # "LEASE"
TransactionType.LEASED             # "LEASED"
```

### Usage Examples

```python
# Creating a loop with transaction type
loop = client.loop_it.create_loop(
    name="123 Main St",
    transaction_type=TransactionType.PURCHASE_OFFER,
    # ... other parameters
)

# Filtering loops by transaction type
loops = client.loop.list_loops(
    profile_id=123,
    transaction_type=TransactionType.LISTING_FOR_SALE
)
```

### Values

| Enum Value | String Value | Description |
|------------|--------------|-------------|
| `PURCHASE_OFFER` | `"PURCHASE_OFFER"` | Purchase offer transaction |
| `LISTING_FOR_SALE` | `"LISTING_FOR_SALE"` | Property listing for sale |
| `PURCHASED` | `"PURCHASED"` | Completed purchase transaction |
| `SOLD` | `"SOLD"` | Completed sale transaction |
| `LEASE` | `"LEASE"` | Lease agreement |
| `LEASED` | `"LEASED"` | Completed lease transaction |

## LoopStatus

Represents the current status of a loop (transaction).

```python
from dotloop import LoopStatus

# Available values
LoopStatus.PRE_OFFER           # "PRE_OFFER"
LoopStatus.PRE_LISTING         # "PRE_LISTING"
LoopStatus.OFFER_SUBMITTED     # "OFFER_SUBMITTED"
LoopStatus.UNDER_CONTRACT      # "UNDER_CONTRACT"
LoopStatus.SOLD                # "SOLD"
LoopStatus.ARCHIVED            # "ARCHIVED"
LoopStatus.CANCELLED           # "CANCELLED"
```

### Usage Examples

```python
# Creating a loop with initial status
loop = client.loop_it.create_loop(
    name="Property Transaction",
    status=LoopStatus.PRE_OFFER,
    # ... other parameters
)

# Updating loop status
updated_loop = client.loop.update_loop(
    profile_id=123,
    loop_id=456,
    status=LoopStatus.UNDER_CONTRACT
)

# Filtering loops by status
active_loops = client.loop.list_loops(
    profile_id=123,
    status=LoopStatus.UNDER_CONTRACT
)
```

### Values

| Enum Value | String Value | Description |
|------------|--------------|-------------|
| `PRE_OFFER` | `"PRE_OFFER"` | Before offer is made |
| `PRE_LISTING` | `"PRE_LISTING"` | Before property is listed |
| `OFFER_SUBMITTED` | `"OFFER_SUBMITTED"` | Offer has been submitted |
| `UNDER_CONTRACT` | `"UNDER_CONTRACT"` | Property is under contract |
| `SOLD` | `"SOLD"` | Transaction completed (sold) |
| `ARCHIVED` | `"ARCHIVED"` | Loop has been archived |
| `CANCELLED` | `"CANCELLED"` | Transaction was cancelled |

## ParticipantRole

Represents the role of a participant in a real estate transaction.

```python
from dotloop import ParticipantRole

# Available values
ParticipantRole.BUYER           # "BUYER"
ParticipantRole.SELLER          # "SELLER"
ParticipantRole.LISTING_AGENT   # "LISTING_AGENT"
ParticipantRole.BUYING_AGENT    # "BUYING_AGENT"
ParticipantRole.AGENT           # "AGENT"
ParticipantRole.LENDER          # "LENDER"
ParticipantRole.TITLE_COMPANY   # "TITLE_COMPANY"
ParticipantRole.ATTORNEY        # "ATTORNEY"
ParticipantRole.INSPECTOR       # "INSPECTOR"
ParticipantRole.APPRAISER       # "APPRAISER"
ParticipantRole.OTHER           # "OTHER"
```

### Usage Examples

```python
# Adding participants with roles
buyer = client.participant.add_participant(
    profile_id=123,
    loop_id=456,
    full_name="John Doe",
    email="john@example.com",
    role=ParticipantRole.BUYER
)

agent = client.participant.add_participant(
    profile_id=123,
    loop_id=456,
    full_name="Jane Smith",
    email="jane@realty.com",
    role=ParticipantRole.LISTING_AGENT
)

# Creating loop with participants
loop = client.loop_it.create_loop(
    name="Property Deal",
    participants=[
        {
            "fullName": "John Doe",
            "email": "john@example.com",
            "role": ParticipantRole.BUYER.value
        },
        {
            "fullName": "Jane Smith",
            "email": "jane@realty.com",
            "role": ParticipantRole.BUYING_AGENT.value
        }
    ],
    # ... other parameters
)
```

### Values

| Enum Value | String Value | Description |
|------------|--------------|-------------|
| `BUYER` | `"BUYER"` | Property buyer |
| `SELLER` | `"SELLER"` | Property seller |
| `LISTING_AGENT` | `"LISTING_AGENT"` | Agent representing the seller |
| `BUYING_AGENT` | `"BUYING_AGENT"` | Agent representing the buyer |
| `AGENT` | `"AGENT"` | General agent role |
| `LENDER` | `"LENDER"` | Mortgage lender |
| `TITLE_COMPANY` | `"TITLE_COMPANY"` | Title company representative |
| `ATTORNEY` | `"ATTORNEY"` | Legal attorney |
| `INSPECTOR` | `"INSPECTOR"` | Property inspector |
| `APPRAISER` | `"APPRAISER"` | Property appraiser |
| `OTHER` | `"OTHER"` | Other role not listed |

## SortDirection

Represents sort direction for list operations.

```python
from dotloop import SortDirection

# Available values
SortDirection.ASC    # "ASC"
SortDirection.DESC   # "DESC"
```

### Usage Examples

```python
# Sorting loops by creation date (newest first)
loops = client.loop.list_loops(
    profile_id=123,
    sort="created",
    sort_direction=SortDirection.DESC
)

# Sorting contacts alphabetically
contacts = client.contact.list_contacts(
    sort="firstName",
    sort_direction=SortDirection.ASC
)
```

### Values

| Enum Value | String Value | Description |
|------------|--------------|-------------|
| `ASC` | `"ASC"` | Ascending order (A-Z, 1-9, oldest first) |
| `DESC` | `"DESC"` | Descending order (Z-A, 9-1, newest first) |

## ProfileType

Represents the type of profile.

```python
from dotloop import ProfileType

# Available values
ProfileType.INDIVIDUAL   # "INDIVIDUAL"
ProfileType.TEAM         # "TEAM"
ProfileType.BROKERAGE    # "BROKERAGE"
```

### Usage Examples

```python
# Creating different types of profiles
individual_profile = client.profile.create_profile(
    name="John Doe",
    type=ProfileType.INDIVIDUAL
)

team_profile = client.profile.create_profile(
    name="Smith Team",
    type=ProfileType.TEAM
)

brokerage_profile = client.profile.create_profile(
    name="ABC Realty",
    type=ProfileType.BROKERAGE
)
```

### Values

| Enum Value | String Value | Description |
|------------|--------------|-------------|
| `INDIVIDUAL` | `"INDIVIDUAL"` | Individual agent profile |
| `TEAM` | `"TEAM"` | Team profile |
| `BROKERAGE` | `"BROKERAGE"` | Brokerage profile |

## LoopSortCategory

Represents available sort categories for loops.

```python
from dotloop import LoopSortCategory

# Available values
LoopSortCategory.DEFAULT                    # "default"
LoopSortCategory.ADDRESS                    # "address"
LoopSortCategory.CREATED                    # "created"
LoopSortCategory.UPDATED                    # "updated"
LoopSortCategory.PURCHASE_PRICE             # "purchase_price"
LoopSortCategory.LISTING_DATE               # "listing_date"
LoopSortCategory.EXPIRATION_DATE            # "expiration_date"
LoopSortCategory.CLOSING_DATE               # "closing_date"
LoopSortCategory.REVIEW_SUBMISSION_DATE     # "review_submission_date"
```

### Usage Examples

```python
# Sort loops by different criteria
loops_by_price = client.loop.list_loops(
    profile_id=123,
    sort=LoopSortCategory.PURCHASE_PRICE,
    sort_direction=SortDirection.DESC
)

loops_by_date = client.loop.list_loops(
    profile_id=123,
    sort=LoopSortCategory.CLOSING_DATE,
    sort_direction=SortDirection.ASC
)

recent_loops = client.loop.list_loops(
    profile_id=123,
    sort=LoopSortCategory.UPDATED,
    sort_direction=SortDirection.DESC
)
```

### Values

| Enum Value | String Value | Description |
|------------|--------------|-------------|
| `DEFAULT` | `"default"` | Default sorting |
| `ADDRESS` | `"address"` | Sort by property address |
| `CREATED` | `"created"` | Sort by creation date |
| `UPDATED` | `"updated"` | Sort by last update date |
| `PURCHASE_PRICE` | `"purchase_price"` | Sort by purchase price |
| `LISTING_DATE` | `"listing_date"` | Sort by listing date |
| `EXPIRATION_DATE` | `"expiration_date"` | Sort by expiration date |
| `CLOSING_DATE` | `"closing_date"` | Sort by closing date |
| `REVIEW_SUBMISSION_DATE` | `"review_submission_date"` | Sort by review submission date |

## WebhookEventType

Represents webhook event types for subscriptions (`eventTypes`).

```python
from dotloop import WebhookEventType

# Available values
WebhookEventType.LOOP_CREATED                 # "LOOP_CREATED"
WebhookEventType.LOOP_UPDATED                 # "LOOP_UPDATED"
WebhookEventType.LOOP_MERGED                  # "LOOP_MERGED"
WebhookEventType.LOOP_PARTICIPANT_CREATED     # "LOOP_PARTICIPANT_CREATED"
WebhookEventType.LOOP_PARTICIPANT_UPDATED     # "LOOP_PARTICIPANT_UPDATED"
WebhookEventType.LOOP_PARTICIPANT_DELETED     # "LOOP_PARTICIPANT_DELETED"
WebhookEventType.CONTACT_CREATED              # "CONTACT_CREATED"
WebhookEventType.CONTACT_UPDATED              # "CONTACT_UPDATED"
WebhookEventType.CONTACT_DELETED              # "CONTACT_DELETED"
WebhookEventType.PROFILE_UPDATED              # "PROFILE_UPDATED"
WebhookEventType.USER_PROFILE_ACTIVATED       # "USER_PROFILE_ACTIVATED"
WebhookEventType.USER_PROFILE_DEACTIVATED     # "USER_PROFILE_DEACTIVATED"
WebhookEventType.USER_ADDED_TO_PROFILE        # "USER_ADDED_TO_PROFILE"
WebhookEventType.USER_REMOVED_FROM_PROFILE    # "USER_REMOVED_FROM_PROFILE"
WebhookEventType.SUBSCRIPTION_REMOVED         # "SUBSCRIPTION_REMOVED"
WebhookEventType.SUBSCRIPTION_DISABLED        # "SUBSCRIPTION_DISABLED"
WebhookEventType.WEBHOOK_ENDPOINT_TEST_EVENT  # "WEBHOOK_ENDPOINT_TEST_EVENT"
```

### Usage Examples

```python
# Create webhook subscription for specific events
subscription = client.webhook.create_subscription(
    url="https://myapp.com/dotloop-webhook",
    target_type="PROFILE",
    target_id=15637525,
    event_types=[
        WebhookEventType.LOOP_CREATED,
        WebhookEventType.LOOP_UPDATED,
    ],
    enabled=True,
)

# Disable a subscription (IDs are UUID strings)
client.webhook.update_subscription(subscription["data"]["id"], enabled=False)
```

### Values

| Enum Value | String Value | Description |
|------------|--------------|-------------|
| `LOOP_CREATED` | `"LOOP_CREATED"` | Loop was created |
| `LOOP_UPDATED` | `"LOOP_UPDATED"` | Loop was updated |
| `LOOP_MERGED` | `"LOOP_MERGED"` | Loops were merged |
| `LOOP_PARTICIPANT_CREATED` | `"LOOP_PARTICIPANT_CREATED"` | Loop participant was created |
| `LOOP_PARTICIPANT_UPDATED` | `"LOOP_PARTICIPANT_UPDATED"` | Loop participant was updated |
| `LOOP_PARTICIPANT_DELETED` | `"LOOP_PARTICIPANT_DELETED"` | Loop participant was deleted |
| `CONTACT_CREATED` | `"CONTACT_CREATED"` | Contact was created |
| `CONTACT_UPDATED` | `"CONTACT_UPDATED"` | Contact was updated |
| `CONTACT_DELETED` | `"CONTACT_DELETED"` | Contact was deleted |
| `PROFILE_UPDATED` | `"PROFILE_UPDATED"` | Profile was updated |
| `USER_PROFILE_ACTIVATED` | `"USER_PROFILE_ACTIVATED"` | User profile was activated |
| `USER_PROFILE_DEACTIVATED` | `"USER_PROFILE_DEACTIVATED"` | User profile was deactivated |
| `USER_ADDED_TO_PROFILE` | `"USER_ADDED_TO_PROFILE"` | User was added to a profile |
| `USER_REMOVED_FROM_PROFILE` | `"USER_REMOVED_FROM_PROFILE"` | User was removed from a profile |
| `SUBSCRIPTION_REMOVED` | `"SUBSCRIPTION_REMOVED"` | Subscription was removed |
| `SUBSCRIPTION_DISABLED` | `"SUBSCRIPTION_DISABLED"` | Subscription was disabled |
| `WEBHOOK_ENDPOINT_TEST_EVENT` | `"WEBHOOK_ENDPOINT_TEST_EVENT"` | Test event sent to webhook endpoint |

## WebhookTargetType

Represents webhook subscription targets (`targetType`).

```python
from dotloop import WebhookTargetType

WebhookTargetType.PROFILE  # "PROFILE"
WebhookTargetType.USER     # "USER"
```

### Supported event types by target type

Dotloop only allows certain `WebhookEventType` values depending on the subscription target type. The wrapper exposes the canonical mapping:

```python
from dotloop import SUPPORTED_WEBHOOK_EVENT_TYPES_BY_TARGET, WebhookTargetType

profile_events = SUPPORTED_WEBHOOK_EVENT_TYPES_BY_TARGET[WebhookTargetType.PROFILE]
user_events = SUPPORTED_WEBHOOK_EVENT_TYPES_BY_TARGET[WebhookTargetType.USER]
```

| Target type | Allowed event types |
| --- | --- |
| `PROFILE` | `LOOP_CREATED`, `LOOP_UPDATED`, `LOOP_MERGED`, `LOOP_PARTICIPANT_CREATED`, `LOOP_PARTICIPANT_UPDATED`, `LOOP_PARTICIPANT_DELETED` |
| `USER` | `CONTACT_CREATED`, `CONTACT_UPDATED`, `CONTACT_DELETED`, `PROFILE_UPDATED`, `USER_PROFILE_ACTIVATED`, `USER_PROFILE_DEACTIVATED`, `USER_ADDED_TO_PROFILE`, `USER_REMOVED_FROM_PROFILE` |

Note: subscription lifecycle events like `SUBSCRIPTION_DISABLED` / `SUBSCRIPTION_REMOVED` may be delivered by Dotloop, but they are not part of the set of application events you can select via `eventTypes` when creating a subscription.

## Using Enums vs Strings

You can use either enum values or their string equivalents:

```python
# Using enums (recommended)
loop = client.loop_it.create_loop(
    name="Property Deal",
    transaction_type=TransactionType.PURCHASE_OFFER,
    status=LoopStatus.PRE_OFFER
)

# Using strings (also valid)
loop = client.loop_it.create_loop(
    name="Property Deal",
    transaction_type="PURCHASE_OFFER",
    status="PRE_OFFER"
)

# Mixed usage (valid but not recommended)
loop = client.loop_it.create_loop(
    name="Property Deal",
    transaction_type=TransactionType.PURCHASE_OFFER,
    status="PRE_OFFER"  # String instead of enum
)
```

## Best Practices

### 1. Always Use Enums

```python
# Good - using enums
participant = client.participant.add_participant(
    profile_id=123,
    loop_id=456,
    full_name="John Doe",
    role=ParticipantRole.BUYER
)

# Avoid - using strings
participant = client.participant.add_participant(
    profile_id=123,
    loop_id=456,
    full_name="John Doe",
    role="BUYER"  # Prone to typos
)
```

### 2. Import What You Need

```python
# Good - specific imports
from dotloop import TransactionType, LoopStatus, ParticipantRole

# Avoid - importing everything
from dotloop import *
```

### 3. Use in Type Hints

```python
from typing import Optional
from dotloop import TransactionType, LoopStatus

def create_property_loop(
    name: str,
    transaction_type: TransactionType,
    status: Optional[LoopStatus] = None
) -> dict:
    """Create a property loop with proper typing."""
    # Implementation
    pass
```

### 4. Validate Enum Values

```python
def validate_transaction_type(transaction_type: str) -> bool:
    """Validate if string is a valid transaction type."""
    try:
        TransactionType(transaction_type)
        return True
    except ValueError:
        return False

# Usage
if validate_transaction_type("PURCHASE_OFFER"):
    print("Valid transaction type")
```

## Related Documentation

- [API Reference](../api-reference/client.md)
- [Type Definitions](types.md)
- [Exceptions](exceptions.md)
- [Quick Start Guide](../getting-started/quickstart.md) 