

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchVideoActions(UniversalBaseModel):
    """
    Video level info for online pipeline usage. For example: skip pattern as defined in https://schema.org/SeekToAction.
    """

    skip_pattern_start_offset_input: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="skipPatternStartOffsetInput"),
        pydantic.Field(
            alias="skipPatternStartOffsetInput",
            description="startOffset_input name as defined in https://schema.org/SeekToAction",
        ),
    ] = None
    """
    startOffset_input name as defined in https://schema.org/SeekToAction
    """

    skip_to_time_pattern: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="skipToTimePattern"),
        pydantic.Field(
            alias="skipToTimePattern", description="Skip to time pattern as defined in https://schema.org/SeekToAction"
        ),
    ] = None
    """
    Skip to time pattern as defined in https://schema.org/SeekToAction
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
