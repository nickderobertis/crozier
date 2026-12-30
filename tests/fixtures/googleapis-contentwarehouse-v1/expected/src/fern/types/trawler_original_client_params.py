

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_original_client_params_client_rpc_type import TrawlerOriginalClientParamsClientRpcType


class TrawlerOriginalClientParams(UniversalBaseModel):
    """
    The information about the original client who starts the request.
    """

    client_cell: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientCell"), pydantic.Field(alias="clientCell")
    ] = None
    client_ip: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientIp"), pydantic.Field(alias="clientIp")
    ] = None
    client_rpc_type: typing_extensions.Annotated[
        typing.Optional[TrawlerOriginalClientParamsClientRpcType],
        FieldMetadata(alias="clientRpcType"),
        pydantic.Field(alias="clientRpcType", description="through which RPC request"),
    ] = None
    """
    through which RPC request
    """

    client_username: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientUsername"), pydantic.Field(alias="clientUsername")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
