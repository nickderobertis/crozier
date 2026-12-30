

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_pronunciation_learning_source import SocialGraphApiProtoPronunciationLearningSource
from .social_graph_api_proto_pronunciation_phonology_type import SocialGraphApiProtoPronunciationPhonologyType


class SocialGraphApiProtoPronunciation(UniversalBaseModel):
    """
    Stores the pronunciation as phoneme for the given word/text. Next ID: 8
    """

    learning_session_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="learningSessionId"),
        pydantic.Field(
            alias="learningSessionId",
            description="All pronunciations with the same learning_session_id were learnt in the same learning flow, e.g. multiple name segments learnt simultaneously from a recording in the Your People UI.",
        ),
    ] = None
    """
    All pronunciations with the same learning_session_id were learnt in the same learning flow, e.g. multiple name segments learnt simultaneously from a recording in the Your People UI.
    """

    learning_source: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoPronunciationLearningSource],
        FieldMetadata(alias="learningSource"),
        pydantic.Field(alias="learningSource"),
    ] = None
    locale: typing.Optional[str] = pydantic.Field(default=None)
    """
    The locale used when learning the pronunciation. BCP-47 language code, e.g. "en-US".
    """

    phonemes: typing.Optional[str] = pydantic.Field(default=None)
    """
    Phoneme sequence representing how the user pronounces |token|. Format is specified by the phonology_type type field, e.g. go/psampa is the preferred phonology type used by the TTS team.
    """

    phonology_type: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoPronunciationPhonologyType],
        FieldMetadata(alias="phonologyType"),
        pydantic.Field(alias="phonologyType"),
    ] = None
    spelling_hint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="spellingHint"),
        pydantic.Field(
            alias="spellingHint",
            description='An optional user-specified spelling of this token, to improve pronunciation learning success rate. E.g. the token may be "Jana" and the spelling hint "jah-nah".',
        ),
    ] = None
    """
    An optional user-specified spelling of this token, to improve pronunciation learning success rate. E.g. the token may be "Jana" and the spelling hint "jah-nah".
    """

    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    Corresponds to a word segment of the contact name. E.g. for a contact with given name "John Doe", last name "Smith" and nickname "Best Dad", |token| can be any of {John, Doe, Smith, Best, Dad}.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
