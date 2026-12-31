

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .vault_wallet_address_address_format import VaultWalletAddressAddressFormat


class VaultWalletAddress(UniversalBaseModel):
    asset_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="assetId"), pydantic.Field(alias="assetId")
    ] = None
    address: typing.Optional[str] = None
    description: typing.Optional[str] = None
    tag: typing.Optional[str] = None
    type: typing.Optional[str] = None
    customer_ref_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="customerRefId"), pydantic.Field(alias="customerRefId")
    ] = None
    address_format: typing_extensions.Annotated[
        typing.Optional[VaultWalletAddressAddressFormat],
        FieldMetadata(alias="addressFormat"),
        pydantic.Field(alias="addressFormat"),
    ] = None
    legacy_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="legacyAddress"), pydantic.Field(alias="legacyAddress")
    ] = None
    enterprise_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="enterpriseAddress"), pydantic.Field(alias="enterpriseAddress")
    ] = None
    bip44address_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="bip44AddressIndex"), pydantic.Field(alias="bip44AddressIndex")
    ] = None
    user_defined: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="userDefined"), pydantic.Field(alias="userDefined")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
