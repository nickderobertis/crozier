

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchVideoIntroduction(UniversalBaseModel):
    """
    Specifies whether a video has an introduction part that can be skipped. An introduction is the beginning part of a video that can be safely skipped without impacting user's understanding of the overall video content.
    """

    has_intro: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasIntro"),
        pydantic.Field(
            alias="hasIntro",
            description="If set to true, it means the video has an introduction spanning from intro_start_ms to intro_end_ms.",
        ),
    ] = None
    """
    If set to true, it means the video has an introduction spanning from intro_start_ms to intro_end_ms.
    """

    intro_end_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="introEndMs"),
        pydantic.Field(
            alias="introEndMs",
            description="Timestamp of the end of an introduction. Will only be set if has_intro is true. Indicates video may be skipped to this timestamp with minimal impact on understanding the overall video contents.",
        ),
    ] = None
    """
    Timestamp of the end of an introduction. Will only be set if has_intro is true. Indicates video may be skipped to this timestamp with minimal impact on understanding the overall video contents.
    """

    intro_start_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="introStartMs"),
        pydantic.Field(
            alias="introStartMs",
            description="Timestamp of the beginning of an introduction. Will only be set if has_intro is true. This value may be nonzero.",
        ),
    ] = None
    """
    Timestamp of the beginning of an introduction. Will only be set if has_intro is true. This value may be nonzero.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
