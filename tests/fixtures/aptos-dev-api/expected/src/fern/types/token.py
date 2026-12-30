

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .royalties import Royalties


class Token(UniversalBaseModel):
    """
    Aptos Token data
    """

    id: str = pydantic.Field()
    """
    token id is the unique identifier of a token. It consists of 3 parts joined with "::". The 3 parts are ${creator_address}::${collection_name}::${token_name}
    """

    contract: str = pydantic.Field()
    """
    Move module id is a string representation of Move module.
    
    Format: "{address}::{module name}"
    
    `address` should be hex-encoded 16 bytes account address
    that is prefixed with `0x` and leading zeros are trimmed.
    
    Module name is case-sensitive.
    
    See [doc](https://diem.github.io/move/modules-and-scripts.html#modules) for more details.
    """

    creator: str = pydantic.Field()
    """
    Hex-encoded 16 bytes Aptos account address.
    
    Prefixed with `0x` and leading zeros are trimmed.
    
    See [doc](https://diem.github.io/move/address.html) for more details.
    """

    supply: int
    royalties: typing.Optional[Royalties] = None
    deleted: typing.Optional[bool] = None
    max: typing.Optional[int] = pydantic.Field(default=None)
    """
    The max number of this token
    """

    uri: str = pydantic.Field()
    """
    The link to the json metadata of the token
    """

    minted_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="mintedAt"),
        pydantic.Field(alias="mintedAt", description="Date and time of the token first minting"),
    ]
    """
    Date and time of the token first minting
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
