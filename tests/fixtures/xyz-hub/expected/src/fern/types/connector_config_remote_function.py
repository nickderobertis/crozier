

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .connector_config_remote_function_type import ConnectorConfigRemoteFunctionType


class ConnectorConfigRemoteFunction(UniversalBaseModel):
    """
    This property has been deprecated, please use remoteFunctions instead.
    """

    type: ConnectorConfigRemoteFunctionType = pydantic.Field()
    """
    The remote function's type.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of this config.
    """

    warm_up: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="warmUp"),
        pydantic.Field(
            alias="warmUp",
            description="The number of containers to keep warmed up by sending health check requests in parallel to the remote function. This function can be disabled by setting warmUp to zero.",
        ),
    ] = None
    """
    The number of containers to keep warmed up by sending health check requests in parallel to the remote function. This function can be disabled by setting warmUp to zero.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
