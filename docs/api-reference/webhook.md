# Webhook Management

`dotloop.webhook.WebhookClient`

- `client.webhook.list_subscriptions()` — List webhook subscriptions.
- `client.webhook.list_subscriptions(enabled=True, next_cursor="...")` — List webhook subscriptions (filter + pagination).
- `client.webhook.get_subscription(subscription_id)` — Get subscription by ID.
- `client.webhook.create_subscription(...)` — Create a subscription.
- `client.webhook.update_subscription(subscription_id, ...)` — Update a subscription.
- `client.webhook.delete_subscription(subscription_id)` — Delete a subscription.
- `client.webhook.list_events(subscription_id)` — List events for a subscription.
- `client.webhook.list_events(subscription_id, delivery_status="FAILED", next_cursor="...")` — List events (filter + pagination).
- `client.webhook.get_event(subscription_id, event_id)` — Get an event by ID.
- `client.webhook.ensure_subscription(...)` — Idempotently create/update a subscription ("upsert").
- `client.webhook.ensure_default_subscriptions(url, ...)` — One-call setup for the common case (PROFILE + USER targets).

## Webhook targets (PROFILE vs USER)

Dotloop webhook subscriptions are created against a `(targetType, targetId)` pair. The target type determines which events you are allowed to subscribe to.

In real integrations, “subscribe to everything valid” usually means **two subscriptions**:

- `PROFILE` target: loop + participant events (target id is typically your `account.defaultProfileId`)
- `USER` target: contact + profile membership events (target id is your `account.id`)

If you provide an invalid `eventTypes` + `targetType` combination, the API commonly returns a validation error.

## Supported webhook event types by target type

The library exposes the canonical mapping in:

- `WebhookTargetType`
- `SUPPORTED_WEBHOOK_EVENT_TYPES_BY_TARGET`

| Target type | Event types |
| --- | --- |
| `PROFILE` | `LOOP_CREATED`, `LOOP_UPDATED`, `LOOP_MERGED`, `LOOP_PARTICIPANT_CREATED`, `LOOP_PARTICIPANT_UPDATED`, `LOOP_PARTICIPANT_DELETED` |
| `USER` | `CONTACT_CREATED`, `CONTACT_UPDATED`, `CONTACT_DELETED`, `PROFILE_UPDATED`, `USER_PROFILE_ACTIVATED`, `USER_PROFILE_DEACTIVATED`, `USER_ADDED_TO_PROFILE`, `USER_REMOVED_FROM_PROFILE` |

## Example: subscribe to all valid events (recommended)

This uses `ensure_default_subscriptions()` which:

- Fetches account details
- Ensures both a PROFILE subscription and a USER subscription exist
- Subscribes to all valid events for each target type

```python
from dotloop import DotloopClient

client = DotloopClient()

results = client.webhook.ensure_default_subscriptions(
    "https://example.com/dotloop-webhook",
    enabled=True,
    signing_key="super_secret_key",  # optional
    external_id="my_external_id",    # optional
)

for result in results:
    print(
        result.action,
        result.subscription_id,
        result.target_type,
        result.target_id,
    )
```

## Example: ensure a single subscription (idempotent)

```python
from dotloop import DotloopClient, WebhookEventType, WebhookTargetType

client = DotloopClient()

result = client.webhook.ensure_subscription(
    url="https://example.com/dotloop-webhook",
    target_type=WebhookTargetType.PROFILE,
    target_id=15637525,
    event_types=[WebhookEventType.LOOP_CREATED, WebhookEventType.LOOP_UPDATED],
    enabled=True,
)

print(result.action, result.subscription_id)
```

## Example: CRUD + events

```python
from dotloop import DotloopClient, WebhookEventType

client = DotloopClient()

subscription = client.webhook.create_subscription(
    url="https://example.com/dotloop-webhook",
    target_type="PROFILE",
    target_id=15637525,
    event_types=[WebhookEventType.LOOP_CREATED, WebhookEventType.LOOP_UPDATED],
    enabled=True,
    signing_key="super_secret_key",
    external_id="my_external_id",
)

subscription_id = subscription["data"]["id"]  # UUID string
client.webhook.update_subscription(subscription_id, enabled=False)

# Filter subscriptions/events
client.webhook.list_subscriptions(enabled=True)
client.webhook.list_events(subscription_id, delivery_status="FAILED")

# Deletions may return 204 No Content (empty dict)
client.webhook.delete_subscription(subscription_id)
```