

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesGovernedDeviceConfig(UniversalBaseModel):
    """
    The identification information for third party devices that integrates with the assistant. All of these fields will be populated by the third party when the query is sent from the third party device. IMPORTANT: The definition of DeviceConfig proto is being moved to //assistant/api/core_types/device_type.proto. All existing references will be updated to point to the new location. If you are adding a reference, use the new one instead. Next Id: 5
    """

    agent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agentId"),
        pydantic.Field(
            alias="agentId",
            description="Pantheon Project ID that uniquely identifies the consumer project ID. Required",
        ),
    ] = None
    """
    Pantheon Project ID that uniquely identifies the consumer project ID. Required
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(
            alias="deviceId", description="Unique identifier for the device. Example: DBCDW098234. Required"
        ),
    ] = None
    """
    Unique identifier for the device. Example: DBCDW098234. Required
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
