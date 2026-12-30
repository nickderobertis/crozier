

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_raw_device_contact_info import (
    AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfo,
)


class AppsPeopleOzExternalMergedpeopleapiAdditionalContainerInfo(UniversalBaseModel):
    """
    Additional information about a container. TO BE DELETED: replaced by DeviceContactInfo.
    """

    raw_device_contact_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiRawDeviceContactInfo]],
        FieldMetadata(alias="rawDeviceContactInfo"),
        pydantic.Field(
            alias="rawDeviceContactInfo",
            description="When the container is a DEVICE_CONTACT, this list provides account information from the raw contact which is the source of this field.",
        ),
    ] = None
    """
    When the container is a DEVICE_CONTACT, this list provides account information from the raw contact which is the source of this field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
