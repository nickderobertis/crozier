

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address
from .big_int_string import BigIntString
from .hex_string import HexString


class Bidder(UniversalBaseModel):
    """
    Sandbox bidder roster entry. The same private key signs transactions, signs EIP-712 bid intents, and acts as the bidder pubkey for the dual-wrap encryption.
    """

    address: Address
    name: str = pydantic.Field()
    """
    Human-readable bidder label, unique per sandbox
    """

    public_key: typing_extensions.Annotated[
        HexString,
        FieldMetadata(alias="publicKey"),
        pydantic.Field(alias="publicKey", description="Compressed secp256k1 public key (33-byte hex)"),
    ]
    """
    Compressed secp256k1 public key (33-byte hex)
    """

    private_key: typing_extensions.Annotated[
        typing.Optional[HexString],
        FieldMetadata(alias="privateKey"),
        pydantic.Field(
            alias="privateKey",
            description="Private key, hex (0x + 64 chars). Returned only in the unauthenticated local `none` auth mode, and only for keys the API generated or an operator imported. Null in `entra` mode and for fixture bidders whose key comes from a PK_* environment override: the server holds the key and signs with it, but never returns it.",
        ),
    ] = None
    """
    Private key, hex (0x + 64 chars). Returned only in the unauthenticated local `none` auth mode, and only for keys the API generated or an operator imported. Null in `entra` mode and for fixture bidders whose key comes from a PK_* environment override: the server holds the key and signs with it, but never returns it.
    """

    eth_balance: typing_extensions.Annotated[
        BigIntString,
        FieldMetadata(alias="ethBalance"),
        pydantic.Field(alias="ethBalance", description="Current ETH balance in wei"),
    ]
    """
    Current ETH balance in wei
    """

    wnok_balance: typing_extensions.Annotated[
        BigIntString,
        FieldMetadata(alias="wnokBalance"),
        pydantic.Field(
            alias="wnokBalance", description='Current WNOK balance in 1-NOK units. "0" until WNOK is reachable.'
        ),
    ]
    """
    Current WNOK balance in 1-NOK units. "0" until WNOK is reachable.
    """

    created_at: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Creation timestamp (unix milliseconds)"),
    ]
    """
    Creation timestamp (unix milliseconds)
    """

    md5: str = pydantic.Field()
    """
    MD5 of canonical (key-sorted) JSON of this DTO. Server-computed; clients compare as opaque strings for cache validation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
