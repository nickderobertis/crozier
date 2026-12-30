

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .order import Order
from .place_trigger_event_type import PlaceTriggerEventType


class PlaceTriggerEvent(UniversalBaseModel):
    type: typing.Optional[PlaceTriggerEventType] = pydantic.Field(default=None)
    """
    The type of the API order event. Always "place".
    """

    order_trigger: typing_extensions.Annotated[
        typing.Optional[Order], FieldMetadata(alias="orderTrigger"), pydantic.Field(alias="orderTrigger")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
