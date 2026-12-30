

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FocusBackendDeviceId(UniversalBaseModel):
    """
    //////////////////// DeviceId ////////////////////// Used by Device Contacts only. For more details see go/fbs-support-for-device-contacts.
    """

    android_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AndroidDeviceId"),
        pydantic.Field(alias="AndroidDeviceId", description="The GServices id on Android. See go/android-id."),
    ] = None
    """
    The GServices id on Android. See go/android-id.
    """

    hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Hash"),
        pydantic.Field(
            alias="Hash",
            description="DeviceId.Hash is a SHA256 of some attribute of the user and device. For Android devices: Hash = SHA256(gaia_account_name + “:” + “1” + “:” + (android id - LSB)); For iOS devices: Hash = TOLOWER(HEX(GMCSComputeUserDeviceToken(userId, iOsDeviceId)) For more details see go/client-instance-id.",
        ),
    ] = None
    """
    DeviceId.Hash is a SHA256 of some attribute of the user and device. For Android devices: Hash = SHA256(gaia_account_name + “:” + “1” + “:” + (android id - LSB)); For iOS devices: Hash = TOLOWER(HEX(GMCSComputeUserDeviceToken(userId, iOsDeviceId)) For more details see go/client-instance-id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
