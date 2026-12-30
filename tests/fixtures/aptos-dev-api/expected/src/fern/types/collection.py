

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Collection(UniversalBaseModel):
    """
    A collection of tokens
    """

    id: str = pydantic.Field()
    """
    A Id of a collection with the format of ${creator_address}::${collection_name}
    """

    name: str
    creator: str = pydantic.Field()
    """
    Hex-encoded 16 bytes Aptos account address.
    
    Prefixed with `0x` and leading zeros are trimmed.
    
    See [doc](https://diem.github.io/move/address.html) for more details.
    """

    max_supply: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxSupply"), pydantic.Field(alias="maxSupply")
    ] = None
    count: int = pydantic.Field()
    """
    the number of tokens in this collection
    """

    description: str
    uri: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
