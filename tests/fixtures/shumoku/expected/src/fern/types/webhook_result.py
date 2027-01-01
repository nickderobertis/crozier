

import typing

from .webhook_result_alert_count import WebhookResultAlertCount
from .webhook_result_link_count import WebhookResultLinkCount

WebhookResult = typing.Union[WebhookResultLinkCount, WebhookResultAlertCount]
