

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sale_created_event_data import SaleCreatedEventData
from .sale_created_event_event import SaleCreatedEventEvent


class SaleCreatedEvent(UniversalBaseModel):
    """
    Triggered when a sale is created.
    """

    id: str
    event: SaleCreatedEventEvent
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    data: SaleCreatedEventData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
