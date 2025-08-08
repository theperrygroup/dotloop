# Webhook Management

`dotloop.webhook.WebhookClient`

- `client.webhook.list_subscriptions()` — List webhook subscriptions.
- `client.webhook.get_subscription(subscription_id)` — Get subscription by ID.
- `client.webhook.create_subscription(...)` — Create a subscription.
- `client.webhook.update_subscription(subscription_id, ...)` — Update a subscription.
- `client.webhook.delete_subscription(subscription_id)` — Delete a subscription.
- `client.webhook.list_events(subscription_id)` — List events for a subscription.
- `client.webhook.get_event(subscription_id, event_id)` — Get an event by ID.