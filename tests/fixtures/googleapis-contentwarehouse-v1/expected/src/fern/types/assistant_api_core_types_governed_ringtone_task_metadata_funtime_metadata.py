

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesGovernedRingtoneTaskMetadataFuntimeMetadata(UniversalBaseModel):
    """
    Used to make timers and alarms more delightful. See go/funtime-engdesign for more details.
    """

    agent_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="agentIds"),
        pydantic.Field(
            alias="agentIds",
            description="For FunTime alarms and timers, the media resources are provided through AOG apps during their ringtone. Multiple AoG agents can satisfy a label. So a random agent will be chosen from those that are supplied. See go/funtime-engdesign.",
        ),
    ] = None
    """
    For FunTime alarms and timers, the media resources are provided through AOG apps during their ringtone. Multiple AoG agents can satisfy a label. So a random agent will be chosen from those that are supplied. See go/funtime-engdesign.
    """

    animation_blob: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="animationBlob"),
        pydantic.Field(
            alias="animationBlob",
            description="These bytes may represent the blob of the Rive animation that we pass to the Opal App. We will deprecate this field if we figure out a solution to load the animation from the web.",
        ),
    ] = None
    """
    These bytes may represent the blob of the Rive animation that we pass to the Opal App. We will deprecate this field if we figure out a solution to load the animation from the web.
    """

    animation_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="animationUrl"),
        pydantic.Field(
            alias="animationUrl",
            description="Url for Rive animation that is brought up on ring. Rive is a lightweight animation library that is compatible with Flutter on Opal. See https://rive.app/.",
        ),
    ] = None
    """
    Url for Rive animation that is brought up on ring. Rive is a lightweight animation library that is compatible with Flutter on Opal. See https://rive.app/.
    """

    timer_hero_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timerHeroUrl"),
        pydantic.Field(
            alias="timerHeroUrl",
            description="The url used to load the image that is at the center of the timer during timer countdown visuals.",
        ),
    ] = None
    """
    The url used to load the image that is at the center of the timer during timer countdown visuals.
    """

    tts_service_request_bytes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ttsServiceRequestBytes"),
        pydantic.Field(
            alias="ttsServiceRequestBytes",
            description="This is used to call S3 to realize the TTS. Is in the form of bytes because of a circular dependency issue in libassistant protos. It is a serialized proto of type speech.s3.TtsServiceRequest.",
        ),
    ] = None
    """
    This is used to call S3 to realize the TTS. Is in the form of bytes because of a circular dependency issue in libassistant protos. It is a serialized proto of type speech.s3.TtsServiceRequest.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
