

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .destination_transfer_peer_path_response import DestinationTransferPeerPathResponse
from .reward_info import RewardInfo
from .source_transfer_peer_path_response import SourceTransferPeerPathResponse


class NetworkRecord(UniversalBaseModel):
    source: typing.Optional[SourceTransferPeerPathResponse] = None
    destination: typing.Optional[DestinationTransferPeerPathResponse] = None
    tx_hash: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="txHash"), pydantic.Field(alias="txHash")
    ] = None
    network_fee: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="networkFee"), pydantic.Field(alias="networkFee")
    ] = None
    asset_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="assetId"), pydantic.Field(alias="assetId")
    ] = None
    net_amount: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="netAmount"),
        pydantic.Field(alias="netAmount", description="The net amount of the transaction, after fee deduction"),
    ] = None
    """
    The net amount of the transaction, after fee deduction
    """

    is_dropped: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isDropped"), pydantic.Field(alias="isDropped")
    ] = None
    type: typing.Optional[str] = None
    destination_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="destinationAddress"), pydantic.Field(alias="destinationAddress")
    ] = None
    source_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceAddress"), pydantic.Field(alias="sourceAddress")
    ] = None
    amount_usd: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="amountUSD"), pydantic.Field(alias="amountUSD")
    ] = None
    index: typing.Optional[float] = None
    reward_info: typing_extensions.Annotated[
        typing.Optional[RewardInfo], FieldMetadata(alias="rewardInfo"), pydantic.Field(alias="rewardInfo")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
