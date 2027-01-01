

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rewards_info import RewardsInfo


class VaultAsset(UniversalBaseModel):
    id: typing.Optional[str] = None
    total: typing.Optional[str] = pydantic.Field(default=None)
    """
    The total wallet balance. In EOS this value includes the network balance, self staking and pending refund. For all other coins it is the balance as it appears on the blockchain.
    """

    balance: typing.Optional[str] = pydantic.Field(default=None)
    """
    Deprecated - replaced by "total"
    """

    available: typing.Optional[str] = pydantic.Field(default=None)
    """
    Funds available for transfer. Equals the blockchain balance minus any locked amounts
    """

    pending: typing.Optional[str] = pydantic.Field(default=None)
    """
    The cumulative balance of all transactions pending to be cleared
    """

    frozen: typing.Optional[str] = pydantic.Field(default=None)
    """
    The cumulative frozen balance
    """

    locked_amount: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lockedAmount"),
        pydantic.Field(
            alias="lockedAmount", description="Funds in outgoing transactions that are not yet published to the network"
        ),
    ] = None
    """
    Funds in outgoing transactions that are not yet published to the network
    """

    staked: typing.Optional[str] = pydantic.Field(default=None)
    """
    Staked balance
    """

    total_staked_cpu: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalStakedCPU"),
        pydantic.Field(alias="totalStakedCPU", description="Deprecated"),
    ] = None
    """
    Deprecated
    """

    total_staked_network: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="totalStakedNetwork"),
        pydantic.Field(alias="totalStakedNetwork", description="Deprecated"),
    ] = None
    """
    Deprecated
    """

    self_staked_cpu: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="selfStakedCPU"),
        pydantic.Field(alias="selfStakedCPU", description="Deprecated"),
    ] = None
    """
    Deprecated
    """

    self_staked_network: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="selfStakedNetwork"),
        pydantic.Field(alias="selfStakedNetwork", description="Deprecated"),
    ] = None
    """
    Deprecated
    """

    pending_refund_cpu: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pendingRefundCPU"),
        pydantic.Field(alias="pendingRefundCPU", description="Deprecated"),
    ] = None
    """
    Deprecated
    """

    pending_refund_network: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pendingRefundNetwork"),
        pydantic.Field(alias="pendingRefundNetwork", description="Deprecated"),
    ] = None
    """
    Deprecated
    """

    block_height: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="blockHeight"), pydantic.Field(alias="blockHeight")
    ] = None
    block_hash: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="blockHash"), pydantic.Field(alias="blockHash")
    ] = None
    rewards_info: typing_extensions.Annotated[
        typing.Optional[RewardsInfo], FieldMetadata(alias="rewardsInfo"), pydantic.Field(alias="rewardsInfo")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
