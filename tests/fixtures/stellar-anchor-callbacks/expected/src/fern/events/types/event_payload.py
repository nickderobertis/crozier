

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.customer import Customer
from ...types.quote import Quote
from .event_payload_transaction import EventPayloadTransaction


class EventPayload(UniversalBaseModel):
    transaction: typing.Optional[EventPayloadTransaction] = None
    quote: typing.Optional[Quote] = None
    customer: typing.Optional[Customer] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
