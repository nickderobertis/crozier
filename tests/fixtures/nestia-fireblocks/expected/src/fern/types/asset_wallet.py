

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssetWallet(UniversalBaseModel):
    vault_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="vaultId"),
        pydantic.Field(
            alias="vaultId",
            description="ID of the vault account. You can [get the vault account by this ID](https://developers.fireblocks.com/reference/get_vault-accounts-vaultaccountid) to retrieve vault properties such as its name, auto fueling, hidden on UI or customer reference ID.",
        ),
    ] = None
    """
    ID of the vault account. You can [get the vault account by this ID](https://developers.fireblocks.com/reference/get_vault-accounts-vaultaccountid) to retrieve vault properties such as its name, auto fueling, hidden on UI or customer reference ID.
    """

    asset_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="assetId"),
        pydantic.Field(
            alias="assetId",
            description="ID of the asset. You can get more information about this asset by using the [supported assets API](https://developers.fireblocks.com/reference/get_supported-assets)",
        ),
    ] = None
    """
    ID of the asset. You can get more information about this asset by using the [supported assets API](https://developers.fireblocks.com/reference/get_supported-assets)
    """

    available: typing.Optional[str] = pydantic.Field(default=None)
    """
    Available balance, available to use in a transaction.
    """

    total: typing.Optional[str] = pydantic.Field(default=None)
    """
    Total balance at the asset wallet, as seen at the blockchain explorers. This includes balance available, and any kind of unavailable balance such as locked, frozen, or others.
    """

    pending: typing.Optional[str] = pydantic.Field(default=None)
    """
    Pending balance.
    """

    staked: typing.Optional[str] = pydantic.Field(default=None)
    """
    Staked balance.
    """

    frozen: typing.Optional[str] = pydantic.Field(default=None)
    """
    Funds frozen due to the anti-money laundering policy at this workspace.
    """

    locked_amount: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lockedAmount"),
        pydantic.Field(alias="lockedAmount", description="Locked balance."),
    ] = None
    """
    Locked balance.
    """

    block_height: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="blockHeight"),
        pydantic.Field(
            alias="blockHeight", description="The height (number) of the block of the balance. Can by empty."
        ),
    ] = None
    """
    The height (number) of the block of the balance. Can by empty.
    """

    block_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="blockHash"),
        pydantic.Field(alias="blockHash", description="The hash of the block of the balance. Can by empty."),
    ] = None
    """
    The hash of the block of the balance. Can by empty.
    """

    creation_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="creationTimestamp"),
        pydantic.Field(
            alias="creationTimestamp", description="Unix timestamp of the time the asset wallet was created."
        ),
    ] = None
    """
    Unix timestamp of the time the asset wallet was created.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
