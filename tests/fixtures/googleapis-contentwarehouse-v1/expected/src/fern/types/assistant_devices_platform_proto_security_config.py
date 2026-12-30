

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_security_config_auth_mechanism_for_remote_requests import (
    AssistantDevicesPlatformProtoSecurityConfigAuthMechanismForRemoteRequests,
)


class AssistantDevicesPlatformProtoSecurityConfig(UniversalBaseModel):
    """
    Encapsulates security configuration for a single intent of a device model.
    """

    auth_mechanism_for_remote_requests: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoSecurityConfigAuthMechanismForRemoteRequests],
        FieldMetadata(alias="authMechanismForRemoteRequests"),
        pydantic.Field(
            alias="authMechanismForRemoteRequests",
            description="Specifies auth mechanism to be used upon remote request for device action.",
        ),
    ] = None
    """
    Specifies auth mechanism to be used upon remote request for device action.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
