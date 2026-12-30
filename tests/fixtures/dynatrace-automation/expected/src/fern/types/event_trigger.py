

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_trigger_config import EventTriggerConfig


class EventTrigger(UniversalBaseModel):
    is_active: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isActive"), pydantic.Field(alias="isActive")
    ] = None
    filter_query: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="filterQuery"), pydantic.Field(alias="filterQuery")
    ] = None
    unique_expression: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uniqueExpression"), pydantic.Field(alias="uniqueExpression")
    ] = None
    trigger_configuration: typing_extensions.Annotated[
        typing.Optional[EventTriggerConfig],
        FieldMetadata(alias="triggerConfiguration"),
        pydantic.Field(alias="triggerConfiguration"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
