

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSpeechCapabilities(UniversalBaseModel):
    """
    DEPRECATED These capabilities are associated with speech detection on devices.
    """

    dsp_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="dspAvailable"),
        pydantic.Field(
            alias="dspAvailable", description="A bool indicating whether device supports dsp based hotword detection."
        ),
    ] = None
    """
    A bool indicating whether device supports dsp based hotword detection.
    """

    unlock_with_hotword_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="unlockWithHotwordAvailable"),
        pydantic.Field(
            alias="unlockWithHotwordAvailable",
            description="A bool indicating whether device supports unlocking device with hotword.",
        ),
    ] = None
    """
    A bool indicating whether device supports unlocking device with hotword.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
