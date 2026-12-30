

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mint_activity_type import MintActivityType


class MintActivity(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Optional[MintActivityType], FieldMetadata(alias="@type"), pydantic.Field(alias="@type")
    ] = None
    creator: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hex-encoded 16 bytes Aptos account address.
    
    Prefixed with `0x` and leading zeros are trimmed.
    
    See [doc](https://diem.github.io/move/address.html) for more details.
    """

    contract: typing.Optional[str] = pydantic.Field(default=None)
    """
    Move module id is a string representation of Move module.
    
    Format: "{address}::{module name}"
    
    `address` should be hex-encoded 16 bytes account address
    that is prefixed with `0x` and leading zeros are trimmed.
    
    Module name is case-sensitive.
    
    See [doc](https://diem.github.io/move/modules-and-scripts.html#modules) for more details.
    """

    token_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tokenId"),
        pydantic.Field(
            alias="tokenId",
            description='token id is the unique identifier of a token. It consists of 3 parts joined with "::". The 3 parts are ${creator_address}::${collection_name}::${token_name}',
        ),
    ] = None
    """
    token id is the unique identifier of a token. It consists of 3 parts joined with "::". The 3 parts are ${creator_address}::${collection_name}::${token_name}
    """

    value: typing.Optional[int] = None
    transaction_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transactionHash"),
        pydantic.Field(
            alias="transactionHash",
            description="All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with\ntwo hex digits per byte.\n\nDifferent with `Address` type, hex-encoded bytes should not trim any zeros.",
        ),
    ] = None
    """
    All bytes data are represented as hex-encoded string prefixed with `0x` and fulfilled with
    two hex digits per byte.
    
    Different with `Address` type, hex-encoded bytes should not trim any zeros.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
