

import typing

from ...types.add_action_alias_request import AddActionAliasRequest
from ...types.add_action_combine_request import AddActionCombineRequest
from ...types.add_action_daemon_request import AddActionDaemonRequest
from ...types.add_action_forward_request import AddActionForwardRequest
from ...types.add_action_reply_all_request import AddActionReplyAllRequest
from ...types.add_action_reply_request import AddActionReplyRequest
from ...types.add_action_send_request import AddActionSendRequest
from ...types.add_action_sms_request import AddActionSmsRequest
from ...types.add_action_webhook_request import AddActionWebhookRequest

UpdateActionRequestBody = typing.Union[
    AddActionCombineRequest,
    AddActionSmsRequest,
    AddActionWebhookRequest,
    AddActionDaemonRequest,
    AddActionSendRequest,
    AddActionForwardRequest,
    AddActionReplyRequest,
    AddActionReplyAllRequest,
    AddActionAliasRequest,
]
