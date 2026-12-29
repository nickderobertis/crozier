

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantDevicesPlatformProtoResponseLimits(UniversalBaseModel):
    """
    Specifies the size limits on responses receivable by the client.
    """

    max_assist_response_size_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxAssistResponseSizeBytes"),
        pydantic.Field(
            alias="maxAssistResponseSizeBytes",
            description="Max size in bytes of the total serialized AssistResponse receivable by the client. If response exceeds this max, response may be modified by the server.",
        ),
    ] = None
    """
    Max size in bytes of the total serialized AssistResponse receivable by the client. If response exceeds this max, response may be modified by the server.
    """

    max_display_lines_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxDisplayLinesBytes"),
        pydantic.Field(
            alias="maxDisplayLinesBytes",
            description="Maximum size in bytes (not characters) of text the display can handle (which may be different from how much the display can show at a time due to scrolling).",
        ),
    ] = None
    """
    Maximum size in bytes (not characters) of text the display can handle (which may be different from how much the display can show at a time due to scrolling).
    """

    max_suggestion_chip_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxSuggestionChipBytes"),
        pydantic.Field(
            alias="maxSuggestionChipBytes",
            description="Maximum size in bytes (not characters) for each suggestion chip.",
        ),
    ] = None
    """
    Maximum size in bytes (not characters) for each suggestion chip.
    """

    max_suggestion_chips: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxSuggestionChips"),
        pydantic.Field(
            alias="maxSuggestionChips",
            description="Maximum number of suggestion chips the device can handle to display.",
        ),
    ] = None
    """
    Maximum number of suggestion chips the device can handle to display.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
