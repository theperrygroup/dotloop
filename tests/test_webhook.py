"""Tests for the WebhookClient."""

import pytest
import responses

from dotloop.webhook import WebhookClient
from dotloop.enums import WebhookEventType
from dotloop.exceptions import AuthenticationError, DotloopError, NotFoundError


class TestWebhookClientInit:
    """Test WebhookClient initialization."""

    def test_init_with_api_key(self) -> None:
        """Test initialization with provided API key."""
        client = WebhookClient(api_key="test_key")
        assert client._api_key == "test_key"

    def test_init_without_api_key_raises_error(self) -> None:
        """Test initialization without API key raises error."""
        with pytest.raises(AuthenticationError):
            WebhookClient()


class TestWebhookClientMethods:
    """Test WebhookClient methods."""

    def setup_method(self) -> None:
        """Set up test client."""
        self.client = WebhookClient(api_key="test_key")

    @responses.activate
    def test_list_subscriptions_success(self) -> None:
        """Test successful subscriptions listing."""
        responses.add(
            responses.GET,
            "https://api-gateway.dotloop.com/public/v2/subscription",
            json={
                "data": [
                    {
                        "id": 1,
                        "name": "My App Webhook",
                        "url": "https://myapp.com/webhook",
                        "active": True,
                        "events": ["LOOP_CREATED", "DOCUMENT_UPLOADED"]
                    },
                    {
                        "id": 2,
                        "name": "Test Webhook",
                        "url": "https://test.com/webhook",
                        "active": False,
                        "events": ["PARTICIPANT_ADDED"]
                    }
                ],
                "meta": {"total": 2}
            },
            status=200
        )

        result = self.client.list_subscriptions()
        
        assert len(result["data"]) == 2
        assert result["data"][0]["name"] == "My App Webhook"
        assert result["data"][0]["active"] is True
        assert result["data"][1]["active"] is False

    @responses.activate
    def test_get_subscription_success(self) -> None:
        """Test successful subscription retrieval."""
        responses.add(
            responses.GET,
            "https://api-gateway.dotloop.com/public/v2/subscription/123",
            json={
                "data": {
                    "id": 123,
                    "name": "My App Webhook",
                    "url": "https://myapp.com/webhook",
                    "active": True,
                    "events": ["LOOP_CREATED", "DOCUMENT_UPLOADED"],
                    "description": "Webhook for loop events"
                }
            },
            status=200
        )

        result = self.client.get_subscription(subscription_id=123)
        
        assert result["data"]["name"] == "My App Webhook"
        assert result["data"]["active"] is True
        assert len(result["data"]["events"]) == 2

    @responses.activate
    def test_create_subscription_success(self) -> None:
        """Test successful subscription creation."""
        responses.add(
            responses.POST,
            "https://api-gateway.dotloop.com/public/v2/subscription",
            json={
                "data": {
                    "id": 999,
                    "name": "New Webhook",
                    "url": "https://newapp.com/webhook",
                    "active": True,
                    "events": ["LOOP_CREATED", "PARTICIPANT_ADDED"]
                }
            },
            status=201
        )

        result = self.client.create_subscription(
            name="New Webhook",
            url="https://newapp.com/webhook",
            events=[WebhookEventType.LOOP_CREATED, WebhookEventType.PARTICIPANT_ADDED]
        )
        
        assert result["data"]["name"] == "New Webhook"
        assert result["data"]["active"] is True

    @responses.activate
    def test_create_subscription_with_string_events(self) -> None:
        """Test subscription creation with string event types."""
        responses.add(
            responses.POST,
            "https://api-gateway.dotloop.com/public/v2/subscription",
            json={
                "data": {
                    "id": 999,
                    "name": "String Events Webhook",
                    "url": "https://app.com/webhook",
                    "active": True,
                    "events": ["DOCUMENT_UPLOADED"]
                }
            },
            status=201
        )

        result = self.client.create_subscription(
            name="String Events Webhook",
            url="https://app.com/webhook",
            events=["DOCUMENT_UPLOADED"]
        )
        
        assert result["data"]["name"] == "String Events Webhook"

    @responses.activate
    def test_update_subscription_success(self) -> None:
        """Test successful subscription update."""
        responses.add(
            responses.PATCH,
            "https://api-gateway.dotloop.com/public/v2/subscription/123",
            json={
                "data": {
                    "id": 123,
                    "name": "Updated Webhook",
                    "url": "https://updated.com/webhook",
                    "active": False,
                    "events": ["LOOP_CREATED"]
                }
            },
            status=200
        )

        result = self.client.update_subscription(
            subscription_id=123,
            name="Updated Webhook",
            url="https://updated.com/webhook",
            active=False
        )
        
        assert result["data"]["name"] == "Updated Webhook"
        assert result["data"]["active"] is False

    @responses.activate
    def test_delete_subscription_success(self) -> None:
        """Test successful subscription deletion."""
        responses.add(
            responses.DELETE,
            "https://api-gateway.dotloop.com/public/v2/subscription/123",
            json={"message": "Subscription deleted successfully"},
            status=200
        )

        result = self.client.delete_subscription(subscription_id=123)
        
        assert "message" in result

    @responses.activate
    def test_list_events_success(self) -> None:
        """Test successful events listing."""
        responses.add(
            responses.GET,
            "https://api-gateway.dotloop.com/public/v2/subscription/123/event",
            json={
                "data": [
                    {
                        "id": 1,
                        "type": "LOOP_CREATED",
                        "status": "SUCCESS",
                        "attempts": 1,
                        "createdDate": "2024-01-15T10:00:00Z"
                    },
                    {
                        "id": 2,
                        "type": "DOCUMENT_UPLOADED",
                        "status": "FAILED",
                        "attempts": 3,
                        "createdDate": "2024-01-15T11:00:00Z"
                    }
                ],
                "meta": {"total": 2}
            },
            status=200
        )

        result = self.client.list_events(subscription_id=123)
        
        assert len(result["data"]) == 2
        assert result["data"][0]["type"] == "LOOP_CREATED"
        assert result["data"][0]["status"] == "SUCCESS"
        assert result["data"][1]["status"] == "FAILED"

    @responses.activate
    def test_get_event_success(self) -> None:
        """Test successful event retrieval."""
        responses.add(
            responses.GET,
            "https://api-gateway.dotloop.com/public/v2/subscription/123/event/456",
            json={
                "data": {
                    "id": 456,
                    "type": "LOOP_CREATED",
                    "status": "SUCCESS",
                    "attempts": 1,
                    "payload": {"loop_id": 789},
                    "response": {"status_code": 200}
                }
            },
            status=200
        )

        result = self.client.get_event(subscription_id=123, event_id=456)
        
        assert result["data"]["type"] == "LOOP_CREATED"
        assert result["data"]["status"] == "SUCCESS"
        assert result["data"]["payload"]["loop_id"] == 789

    @responses.activate
    def test_activate_subscription_success(self) -> None:
        """Test successful subscription activation."""
        responses.add(
            responses.PATCH,
            "https://api-gateway.dotloop.com/public/v2/subscription/123",
            json={
                "data": {
                    "id": 123,
                    "name": "Test Webhook",
                    "active": True
                }
            },
            status=200
        )

        result = self.client.activate_subscription(subscription_id=123)
        
        assert result["data"]["active"] is True

    @responses.activate
    def test_deactivate_subscription_success(self) -> None:
        """Test successful subscription deactivation."""
        responses.add(
            responses.PATCH,
            "https://api-gateway.dotloop.com/public/v2/subscription/123",
            json={
                "data": {
                    "id": 123,
                    "name": "Test Webhook",
                    "active": False
                }
            },
            status=200
        )

        result = self.client.deactivate_subscription(subscription_id=123)
        
        assert result["data"]["active"] is False

    @responses.activate
    def test_get_subscription_summary_success(self) -> None:
        """Test successful subscription summary generation."""
        responses.add(
            responses.GET,
            "https://api-gateway.dotloop.com/public/v2/subscription/123/event",
            json={
                "data": [
                    {"id": 1, "type": "LOOP_CREATED", "status": "SUCCESS"},
                    {"id": 2, "type": "DOCUMENT_UPLOADED", "status": "SUCCESS"},
                    {"id": 3, "type": "LOOP_CREATED", "status": "FAILED"}
                ],
                "meta": {"total": 3}
            },
            status=200
        )

        result = self.client.get_subscription_summary(subscription_id=123)
        
        assert result["subscription_id"] == 123
        assert result["total_events"] == 3
        assert result["successful_events"] == 2
        assert result["failed_events"] == 1
        assert result["success_rate"] == 66.66666666666666

    @responses.activate
    def test_get_all_subscriptions_summary_success(self) -> None:
        """Test all subscriptions summary generation."""
        responses.add(
            responses.GET,
            "https://api-gateway.dotloop.com/public/v2/subscription",
            json={
                "data": [
                    {
                        "id": 1,
                        "name": "Active Webhook",
                        "url": "https://app1.com/webhook",
                        "isActive": True,
                        "events": ["LOOP_CREATED", "DOCUMENT_UPLOADED"]
                    },
                    {
                        "id": 2,
                        "name": "Inactive Webhook",
                        "url": "https://app2.com/webhook",
                        "isActive": False,
                        "events": ["PARTICIPANT_ADDED"]
                    }
                ],
                "meta": {"total": 2}
            },
            status=200
        )

        result = self.client.get_all_subscriptions_summary()
        
        assert result["total_subscriptions"] == 2
        assert result["active_subscriptions"] == 1
        assert result["inactive_subscriptions"] == 1
        assert result["unique_urls"] == 2
        assert result["unique_event_types"] == 3

    @responses.activate
    def test_get_subscription_not_found(self) -> None:
        """Test subscription retrieval with not found error."""
        responses.add(
            responses.GET,
            "https://api-gateway.dotloop.com/public/v2/subscription/123",
            json={"message": "Subscription not found"},
            status=404
        )

        with pytest.raises(NotFoundError) as exc_info:
            self.client.get_subscription(subscription_id=123)
        
        assert "Resource not found" in str(exc_info.value)
        assert exc_info.value.status_code == 404 