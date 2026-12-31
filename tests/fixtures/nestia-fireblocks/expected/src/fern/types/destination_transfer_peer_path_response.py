

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .destination_transfer_peer_path_response_sub_type import DestinationTransferPeerPathResponseSubType
from .transfer_peer_path_type import TransferPeerPathType


class DestinationTransferPeerPathResponse(UniversalBaseModel):
    sub_type: typing_extensions.Annotated[
        typing.Optional[DestinationTransferPeerPathResponseSubType],
        FieldMetadata(alias="subType"),
        pydantic.Field(
            alias="subType",
            description="In case the type is set to `EXCHANGE_ACCOUNT` or `FIAT_ACCOUNT`, the specific exchange vendor name or fiat vendor name.In case the type is set to `INTERNAL_WALLET` or `EXTERNAL_WALLET`, the subType is set to `Internal` or `External`.",
        ),
    ] = None
    """
    In case the type is set to `EXCHANGE_ACCOUNT` or `FIAT_ACCOUNT`, the specific exchange vendor name or fiat vendor name.In case the type is set to `INTERNAL_WALLET` or `EXTERNAL_WALLET`, the subType is set to `Internal` or `External`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the peer. You can retrieve the ID of each venue object using the endpoints for [listing vault accounts](https://developers.fireblocks.com/reference/get_vault-accounts-paged), [listing exchange account](https://developers.fireblocks.com/reference/get_exchange-accounts), [listing fiat accounts](https://developers.fireblocks.com/reference/get_fiat-accounts), [listing internal wallets](https://developers.fireblocks.com/reference/get_internal-wallets), [listing external wallets](https://developers.fireblocks.com/reference/get_external-wallets), [listing network connections](https://developers.fireblocks.com/reference/get_network-connections). For the other types, this parameter is not needed.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the peer.
    """

    type: TransferPeerPathType
    wallet_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="walletId"), pydantic.Field(alias="walletId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
