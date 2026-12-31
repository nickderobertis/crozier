

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HealthChain(UniversalBaseModel):
    """
    On-chain reachability and head state
    """

    rpc_url: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="rpcUrl"),
        pydantic.Field(
            alias="rpcUrl", description="Sanitised RPC endpoint — protocol://host[:port] only, no credentials or path"
        ),
    ]
    """
    Sanitised RPC endpoint — protocol://host[:port] only, no credentials or path
    """

    chain_id: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="chainId"),
        pydantic.Field(alias="chainId", description="EVM chainId reported by the provider, or null when unreachable"),
    ] = None
    """
    EVM chainId reported by the provider, or null when unreachable
    """

    head: typing.Optional[float] = pydantic.Field(default=None)
    """
    Chain head block number, or null when unreachable
    """

    head_reachable: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="headReachable"),
        pydantic.Field(
            alias="headReachable",
            description="True iff the backend could read the chain head at the time of this request",
        ),
    ]
    """
    True iff the backend could read the chain head at the time of this request
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
