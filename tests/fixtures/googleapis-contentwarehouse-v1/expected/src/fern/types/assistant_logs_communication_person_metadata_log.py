

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_communication_device_contact_info_log import AssistantLogsCommunicationDeviceContactInfoLog


class AssistantLogsCommunicationPersonMetadataLog(UniversalBaseModel):
    """
    This is the log version of apps.people.oz.external.mergedpeopleapi.PersonMetadata Next ID: 2
    """

    device_contact_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsCommunicationDeviceContactInfoLog]],
        FieldMetadata(alias="deviceContactInfo"),
        pydantic.Field(alias="deviceContactInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
