

import typing

from ...types.result_envelope import ResultEnvelope
from ...types.status_envelope import StatusEnvelope

ReceiveWebhookRequest = typing.Union[StatusEnvelope, ResultEnvelope]
