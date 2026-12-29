

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_cloud_endpoint import AssistantDevicesPlatformProtoCloudEndpoint


class AssistantDevicesPlatformProtoCloudCapability(UniversalBaseModel):
    """
    States the cloud capabilities of the device, i.e. the endpoint(s) to use for cloud execution of Actions or Registration.
    """

    cloud_endpoints: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantDevicesPlatformProtoCloudEndpoint]],
        FieldMetadata(alias="cloudEndpoints"),
        pydantic.Field(
            alias="cloudEndpoints",
            description="The list of CloudEndpoints supported by this Device Model. Note that each should have a unique |name|. If any cloud endpoints are provided here, then the first one in the list will be used by default for all Cloud Execution. An Intent may override the default by providing an |execution_config|.",
        ),
    ] = None
    """
    The list of CloudEndpoints supported by this Device Model. Note that each should have a unique |name|. If any cloud endpoints are provided here, then the first one in the list will be used by default for all Cloud Execution. An Intent may override the default by providing an |execution_config|.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
