

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_communication_raw_device_contact_info_log import AssistantLogsCommunicationRawDeviceContactInfoLog


class AssistantLogsCommunicationPhoneLog(UniversalBaseModel):
    """
    This is the log version of apps.people.oz.external.mergedpeopleapi.Phone proto. Next ID: 3
    """

    raw_device_contact_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsCommunicationRawDeviceContactInfoLog]],
        FieldMetadata(alias="rawDeviceContactInfo"),
        pydantic.Field(
            alias="rawDeviceContactInfo",
            description="This list provides account information from the raw contact which is the source of this field.",
        ),
    ] = None
    """
    This list provides account information from the raw contact which is the source of this field.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Label for phone number in the Contacts app. It can have standard values provided by the app e.g. MOBILE, HOME, WORK etc, but users are allowed to modify. So essentially it becomes user content.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
