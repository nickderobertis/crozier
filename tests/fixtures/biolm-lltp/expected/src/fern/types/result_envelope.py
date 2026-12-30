

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .biosecurity_block import BiosecurityBlock
from .lineage import Lineage
from .lltp_version import LltpVersion
from .message_id import MessageId
from .order_id import OrderId
from .participant import Participant
from .result_envelope_message_type import ResultEnvelopeMessageType
from .result_payload import ResultPayload
from .timestamp import Timestamp


class ResultEnvelope(UniversalBaseModel):
    message_type: ResultEnvelopeMessageType
    result: ResultPayload
    lltp_version: LltpVersion
    message_id: MessageId
    order_id: OrderId
    timestamp: Timestamp
    sender: Participant
    recipient: Participant
    biosecurity: BiosecurityBlock
    lineage: Lineage
    signature: typing.Optional[str] = pydantic.Field(default=None)
    """
    Detached JWS signature over canonicalized envelope (MUST for ORDER and RESULT)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
