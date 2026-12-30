

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCarSettingsCapabilities(UniversalBaseModel):
    """
    Capabilities that are associated with Assistant Settings on auto surfaces.
    """

    play_warmer_welcome: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="playWarmerWelcome"),
        pydantic.Field(
            alias="playWarmerWelcome",
            description="If true, it indicates that the auto surface client should receive a warmer welcome TTS for signed-out users. For signed-in user, we will rely on server side metadata. go/aaae:preview-lang",
        ),
    ] = None
    """
    If true, it indicates that the auto surface client should receive a warmer welcome TTS for signed-out users. For signed-in user, we will rely on server side metadata. go/aaae:preview-lang
    """

    supports_adding_cars: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsAddingCars"),
        pydantic.Field(
            alias="supportsAddingCars",
            description="If true, it indicates that the client can be used to add cars after account linking with the OEM.",
        ),
    ] = None
    """
    If true, it indicates that the client can be used to add cars after account linking with the OEM.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
