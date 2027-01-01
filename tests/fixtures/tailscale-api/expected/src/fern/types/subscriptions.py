

import typing

from .subscriptions_item import SubscriptionsItem

Subscriptions = typing.List[SubscriptionsItem]
"""
The list of subscribed events that trigger POST requests to the configured endpoint URL.
Learn more about [webhook events](/kb/1213/webhooks#events).
"""
