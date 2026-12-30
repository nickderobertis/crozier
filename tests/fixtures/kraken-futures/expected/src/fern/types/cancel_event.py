

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cancel_event_type import CancelEventType
from .order import Order


class CancelEvent(UniversalBaseModel):
    uid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique id of order
    """

    type: typing.Optional[CancelEventType] = pydantic.Field(default=None)
    """
    The type of the API order event. Always "place".
    """

    order: typing.Optional[Order] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
