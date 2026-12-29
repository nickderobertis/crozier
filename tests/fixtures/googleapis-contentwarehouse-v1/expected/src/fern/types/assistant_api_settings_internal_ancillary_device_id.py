

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_device_id import AssistantApiCoreTypesDeviceId


class AssistantApiSettingsInternalAncillaryDeviceId(UniversalBaseModel):
    """
    Represents supporting device ids.
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(
            alias="deviceId",
            description="Contains device ids known to devices. eg. For ATV, it contains client_instance_id and cast_id.",
        ),
    ] = None
    """
    Contains device ids known to devices. eg. For ATV, it contains client_instance_id and cast_id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
