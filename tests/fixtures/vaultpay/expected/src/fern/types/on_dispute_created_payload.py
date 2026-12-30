

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dispute import Dispute
from .on_dispute_created_payload_type import OnDisputeCreatedPayloadType


class OnDisputeCreatedPayload(UniversalBaseModel):
    id: typing.Optional[str] = None
    type: typing.Optional[OnDisputeCreatedPayloadType] = None
    created_at: typing.Optional[dt.datetime] = None
    data: typing.Optional[Dispute] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
