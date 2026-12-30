

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageRepositoryLanguageIdentificationResult(UniversalBaseModel):
    locale_stripped: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="localeStripped"),
        pydantic.Field(
            alias="localeStripped",
            description="Whether the locale got stripped from the original result before further processing.",
        ),
    ] = None
    """
    Whether the locale got stripped from the original result before further processing.
    """

    s3top_locale: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3TopLocale"),
        pydantic.Field(
            alias="s3TopLocale", description="From cs/symbol:speech.s3.LanguageIdentificationResult owned by go/s3."
        ),
    ] = None
    """
    From cs/symbol:speech.s3.LanguageIdentificationResult owned by go/s3.
    """

    yt_caps_audio_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ytCapsAudioLanguage"),
        pydantic.Field(
            alias="ytCapsAudioLanguage",
            description="From cs/symbol:video_platform.operation.AudioLanguage owned gy go/ytcaps.",
        ),
    ] = None
    """
    From cs/symbol:video_platform.operation.AudioLanguage owned gy go/ytcaps.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
