

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_trigger_preview_response_trigger_configuration import EventTriggerPreviewResponseTriggerConfiguration


class EventTriggerPreviewResponse(UniversalBaseModel):
    trigger_configuration: typing_extensions.Annotated[
        EventTriggerPreviewResponseTriggerConfiguration,
        FieldMetadata(alias="triggerConfiguration"),
        pydantic.Field(alias="triggerConfiguration"),
    ]
    filter_query: typing_extensions.Annotated[
        str, FieldMetadata(alias="filterQuery"), pydantic.Field(alias="filterQuery")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
