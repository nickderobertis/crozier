

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lead_created_event_data import LeadCreatedEventData
from .lead_created_event_event import LeadCreatedEventEvent


class LeadCreatedEvent(UniversalBaseModel):
    """
    Triggered when a lead is created.
    """

    id: str
    event: LeadCreatedEventEvent
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    data: LeadCreatedEventData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
