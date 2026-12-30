

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantVerticalsHomeautomationProtoDeviceTargetingOutputQueryInfo(UniversalBaseModel):
    """
    Next ID: 5
    """

    annotated_span_device: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="annotatedSpanDevice"),
        pydantic.Field(alias="annotatedSpanDevice", description="The query span for device mention."),
    ] = None
    """
    The query span for device mention.
    """

    annotated_span_room: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="annotatedSpanRoom"),
        pydantic.Field(alias="annotatedSpanRoom", description="The query span for room mention."),
    ] = None
    """
    The query span for room mention.
    """

    annotated_span_structure: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="annotatedSpanStructure"),
        pydantic.Field(alias="annotatedSpanStructure", description="The query span for structure mention."),
    ] = None
    """
    The query span for structure mention.
    """

    processed_mentioned_span: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="processedMentionedSpan"),
        pydantic.Field(
            alias="processedMentionedSpan", description="This field is from query_info.processed_mentioned_span in DTO."
        ),
    ] = None
    """
    This field is from query_info.processed_mentioned_span in DTO.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
