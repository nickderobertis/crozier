

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .message_id import MessageId
from .order_id import OrderId


class ProblemDetails(UniversalBaseModel):
    type: str
    title: str
    status: int
    detail: typing.Optional[str] = None
    instance: typing.Optional[str] = None
    order_id: typing.Optional[OrderId] = None
    message_id: typing.Optional[MessageId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
