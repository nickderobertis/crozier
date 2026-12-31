

import typing

from .email_action_mutable import EmailActionMutable
from .webhook_action_mutable import WebhookActionMutable

ActionMutable = typing.Union[EmailActionMutable, WebhookActionMutable]
