

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ownership_source import OwnershipSource


class Ownership(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Ownership Id has the format of "${tokenID}::${ownerAddress}". ${tokenID}::${ownerAddress}, fully destructured, becomes ${creator_address}::${collection_name}::${token_name}::${ownerAddress}
    """

    token_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="tokenId"),
        pydantic.Field(
            alias="tokenId",
            description='token id is the unique identifier of a token. It consists of 3 parts joined with "::". The 3 parts are ${creator_address}::${collection_name}::${token_name}',
        ),
    ]
    """
    token id is the unique identifier of a token. It consists of 3 parts joined with "::". The 3 parts are ${creator_address}::${collection_name}::${token_name}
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

    collection: str = pydantic.Field()
    """
    A Id of a collection with the format of ${creator_address}::${collection_name}
    """

    owner: str = pydantic.Field()
    """
    Hex-encoded 16 bytes Aptos account address.
    
    Prefixed with `0x` and leading zeros are trimmed.
    
    See [doc](https://diem.github.io/move/address.html) for more details.
    """

    value: int = pydantic.Field()
    """
    the number of the tokens in this ownership
    """

    source: typing.Optional[OwnershipSource] = None
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    creator: str = pydantic.Field()
    """
    Hex-encoded 16 bytes Aptos account address.
    
    Prefixed with `0x` and leading zeros are trimmed.
    
    See [doc](https://diem.github.io/move/address.html) for more details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
