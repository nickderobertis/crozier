

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsCarrierCallDeviceSettings(UniversalBaseModel):
    """
    Carrier related call settings on the device.
    """

    allow_incoming_calls: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowIncomingCalls"),
        pydantic.Field(
            alias="allowIncomingCalls", description="Whether this device is allowed to receive incoming PSTN calls."
        ),
    ] = None
    """
    Whether this device is allowed to receive incoming PSTN calls.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
