

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content import Content


class EventCompaction(UniversalBaseModel):
    """
    The compaction of the events.
    """

    start_timestamp: typing_extensions.Annotated[
        float, FieldMetadata(alias="startTimestamp"), pydantic.Field(alias="startTimestamp")
    ]
    end_timestamp: typing_extensions.Annotated[
        float, FieldMetadata(alias="endTimestamp"), pydantic.Field(alias="endTimestamp")
    ]
    compacted_content: typing_extensions.Annotated[
        Content, FieldMetadata(alias="compactedContent"), pydantic.Field(alias="compactedContent")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
