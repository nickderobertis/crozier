

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_device_contact_extra_metadata import (
    AppsPeopleOzExternalMergedpeopleapiDeviceContactExtraMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_device_contact_id import (
    AppsPeopleOzExternalMergedpeopleapiDeviceContactId,
)
from .apps_people_oz_external_mergedpeopleapi_raw_device_contact_info import (
    AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfo,
)


class AppsPeopleOzExternalMergedpeopleapiDeviceContactInfo(UniversalBaseModel):
    """
    Device contact information.
    """

    device_contact_metadata: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiDeviceContactExtraMetadata],
        FieldMetadata(alias="deviceContactMetadata"),
        pydantic.Field(alias="deviceContactMetadata", description="Metadata for this device contact."),
    ] = None
    """
    Metadata for this device contact.
    """

    has_cross_device_data: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasCrossDeviceData"),
        pydantic.Field(
            alias="hasCrossDeviceData",
            description="Output only. True if any of the contact's phone, email or address fields can be used on devices other than the one it originated from. Note that there can be other fields, typically name, and metadata such as some of the raw_contact_infos that can be used on other devices. Assigned by the server.",
        ),
    ] = None
    """
    Output only. True if any of the contact's phone, email or address fields can be used on devices other than the one it originated from. Note that there can be other fields, typically name, and metadata such as some of the raw_contact_infos that can be used on other devices. Assigned by the server.
    """

    id: typing.Optional[AppsPeopleOzExternalMergedpeopleapiDeviceContactId] = pydantic.Field(default=None)
    """
    Id of the device contact.
    """

    last_client_update_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastClientUpdateTime"),
        pydantic.Field(alias="lastClientUpdateTime", description="Last time a device contact was updated on device."),
    ] = None
    """
    Last time a device contact was updated on device.
    """

    lookup_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lookupKey"),
        pydantic.Field(
            alias="lookupKey",
            description="An opaque value used by the device to look up this contact if its row id changed as a result of a sync or aggregation. See: https://developer.android.com/reference/android/provider/ContactsContract.ContactsColumns.html#LOOKUP_KEY",
        ),
    ] = None
    """
    An opaque value used by the device to look up this contact if its row id changed as a result of a sync or aggregation. See: https://developer.android.com/reference/android/provider/ContactsContract.ContactsColumns.html#LOOKUP_KEY
    """

    raw_contact_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfo]],
        FieldMetadata(alias="rawContactInfo"),
        pydantic.Field(
            alias="rawContactInfo", description="Info about the raw device contacts that make up this device contact."
        ),
    ] = None
    """
    Info about the raw device contacts that make up this device contact.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
