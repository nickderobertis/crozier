

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_timedtext_s4ali_results_speech_class import VideoTimedtextS4AliResultsSpeechClass
from .video_timedtext_s4lang_score import VideoTimedtextS4LangScore


class VideoTimedtextS4AliResults(UniversalBaseModel):
    lang_results: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoTimedtextS4LangScore]],
        FieldMetadata(alias="langResults"),
        pydantic.Field(
            alias="langResults", description="The complete list of language scores, sorted from high score to low."
        ),
    ] = None
    """
    The complete list of language scores, sorted from high score to low.
    """

    speech_class: typing_extensions.Annotated[
        typing.Optional[VideoTimedtextS4AliResultsSpeechClass],
        FieldMetadata(alias="speechClass"),
        pydantic.Field(alias="speechClass", description="What kind of speech (if any) was detected."),
    ] = None
    """
    What kind of speech (if any) was detected.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
