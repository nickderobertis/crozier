

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_speech_recognition_alternative import ImageRepositorySpeechRecognitionAlternative


class ImageRepositorySpeechRecognitionResult(UniversalBaseModel):
    """
    A speech recognition result corresponding to a portion of the audio. This field is copied from cloud/speech/v1p1beta1/cloud_speech.proto. Amarna needs to have a standalone version as v1p1beta1/cloud_speech.proto is in the for of versioned proto and it breaks other prod code depending on Amarna's video schema.
    """

    alternatives: typing.Optional[typing.List[ImageRepositorySpeechRecognitionAlternative]] = pydantic.Field(
        default=None
    )
    """
    May contain one or more recognition hypotheses (up to the maximum specified in `max_alternatives`). These alternatives are ordered in terms of accuracy, with the top (first) alternative being the most probable, as ranked by the recognizer.
    """

    channel_tag: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="channelTag"),
        pydantic.Field(
            alias="channelTag",
            description="For multi-channel audio, this is the channel number corresponding to the recognized result for the audio from that channel. For audio_channel_count = N, its output values can range from '1' to 'N'.",
        ),
    ] = None
    """
    For multi-channel audio, this is the channel number corresponding to the recognized result for the audio from that channel. For audio_channel_count = N, its output values can range from '1' to 'N'.
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(
            alias="languageCode",
            description="The [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag of the language in this result. This language code was detected to have the most likelihood of being spoken in the audio.",
        ),
    ] = None
    """
    The [BCP-47](https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag of the language in this result. This language code was detected to have the most likelihood of being spoken in the audio.
    """

    result_end_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resultEndTime"),
        pydantic.Field(
            alias="resultEndTime",
            description="Time offset of the end of this result relative to the beginning of the audio. This field is internal-only and is used to order results based on their timestamps.",
        ),
    ] = None
    """
    Time offset of the end of this result relative to the beginning of the audio. This field is internal-only and is used to order results based on their timestamps.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
