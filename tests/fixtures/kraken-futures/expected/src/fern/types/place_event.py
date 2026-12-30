

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .order import Order
from .place_event_type import PlaceEventType


class PlaceEvent(UniversalBaseModel):
    type: typing.Optional[PlaceEventType] = pydantic.Field(default=None)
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
