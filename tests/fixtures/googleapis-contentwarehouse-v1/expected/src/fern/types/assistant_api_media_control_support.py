

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiMediaControlSupport(UniversalBaseModel):
    skip_confirmations_while_playing: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="skipConfirmationsWhilePlaying"),
        pydantic.Field(
            alias="skipConfirmationsWhilePlaying",
            description="Whether to prevent confirmations (text, tts) for media control actions while media is playing so that the media session is not interrupted.",
        ),
    ] = None
    """
    Whether to prevent confirmations (text, tts) for media control actions while media is playing so that the media session is not interrupted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
