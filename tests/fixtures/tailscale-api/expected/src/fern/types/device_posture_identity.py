

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DevicePostureIdentity(UniversalBaseModel):
    """
    Contains extra identifiers from the device when the tailnet it is connected to has device posture identification collection enabled.
    If the device has not opted-in to posture identification collection, this will contain {"disabled": true}.
    Learn more about posture identity at https://tailscale.com/kb/1326/device-identity.
    """

    serial_numbers: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="serialNumbers"), pydantic.Field(alias="serialNumbers")
    ] = None
    disabled: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
