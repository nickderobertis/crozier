

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .edit_event_type import EditEventType
from .order import Order


class EditEvent(UniversalBaseModel):
    type: typing.Optional[EditEventType] = pydantic.Field(default=None)
    """
    The type of the API order event. Always "place".
    """

    old: typing.Optional[Order] = None
    new: typing.Optional[Order] = None
    reduced_quantity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="reducedQuantity"),
        pydantic.Field(
            alias="reducedQuantity",
            description="The amount of quantity that was removed from the edited order or null if the order is not a reduce only.",
        ),
    ] = None
    """
    The amount of quantity that was removed from the edited order or null if the order is not a reduce only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
