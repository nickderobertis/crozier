

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .focus_backend_device_id import FocusBackendDeviceId


class FocusBackendDeviceContactId(UniversalBaseModel):
    """
    //////////////////// DeviceContactId ////////////////////// Used by Device Contacts only. For more details see go/fbs-support-for-device-contacts.
    """

    contact_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ContactId"),
        pydantic.Field(alias="ContactId", description="DeviceContact Id."),
    ] = None
    """
    DeviceContact Id.
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[FocusBackendDeviceId],
        FieldMetadata(alias="DeviceId"),
        pydantic.Field(alias="DeviceId", description="Device Id."),
    ] = None
    """
    Device Id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
