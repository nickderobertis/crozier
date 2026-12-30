

import typing

from .lead_created_event import LeadCreatedEvent
from .link_clicked_event import LinkClickedEvent
from .link_webhook_event import LinkWebhookEvent
from .sale_created_event import SaleCreatedEvent

WebhookEvent = typing.Union[LinkWebhookEvent, LinkClickedEvent, LeadCreatedEvent, SaleCreatedEvent]
