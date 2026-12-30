

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_communication_raw_device_contact_info_log import AssistantLogsCommunicationRawDeviceContactInfoLog


class AssistantLogsCommunicationDeviceContactInfoLog(UniversalBaseModel):
    """
    This is the log version of apps.people.oz.external.mergedpeopleapi.DeviceContactInfo Next ID: 2
    """

    raw_contact_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsCommunicationRawDeviceContactInfoLog]],
        FieldMetadata(alias="rawContactInfo"),
        pydantic.Field(
            alias="rawContactInfo",
            description="This list provides account information from the raw contact which is the source of this field.",
        ),
    ] = None
    """
    This list provides account information from the raw contact which is the source of this field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
