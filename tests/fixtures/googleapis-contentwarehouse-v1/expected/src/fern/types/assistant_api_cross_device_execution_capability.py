

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCrossDeviceExecutionCapability(UniversalBaseModel):
    local_connectivity_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="localConnectivityEnabled"),
        pydantic.Field(
            alias="localConnectivityEnabled",
            description="Whether the device has torus/usonia capabililities enabled or not.",
        ),
    ] = None
    """
    Whether the device has torus/usonia capabililities enabled or not.
    """

    remote_cast_media_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="remoteCastMediaEnabled"),
        pydantic.Field(
            alias="remoteCastMediaEnabled",
            description="Whether the device supports cast media originated from a remote device to be executed through local execution and can upload results asynchronously. Needs to be checked before sending remote media initiation through local channel since it needs an async result upload path.",
        ),
    ] = None
    """
    Whether the device supports cast media originated from a remote device to be executed through local execution and can upload results asynchronously. Needs to be checked before sending remote media initiation through local channel since it needs an async result upload path.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
