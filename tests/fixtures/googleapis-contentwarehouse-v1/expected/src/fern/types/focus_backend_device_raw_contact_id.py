

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .focus_backend_device_id import FocusBackendDeviceId


class FocusBackendDeviceRawContactId(UniversalBaseModel):
    """
    //////////////////// DeviceRawContactId ////////////////////// Used by Device Contacts Only. The Raw ID as assigned to the original contact on the device. For more details see go/fbs-support-for-device-contacts.
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[FocusBackendDeviceId], FieldMetadata(alias="DeviceId"), pydantic.Field(alias="DeviceId")
    ] = None
    raw_contact_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RawContactId"),
        pydantic.Field(
            alias="RawContactId",
            description="Raw ID assigned by the device. Cast this field to string in javascript to make it compile in js.",
        ),
    ] = None
    """
    Raw ID assigned by the device. Cast this field to string in javascript to make it compile in js.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
