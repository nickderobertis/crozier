

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BlockInfo(UniversalBaseModel):
    """
    The block hash and height of the block that this transaction was mined in.
         **Note**: If an outgoing transaction uses the destinations object with more than one value in the array, blockHash is set to null.
    """

    block_height: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="blockHeight"), pydantic.Field(alias="blockHeight")
    ] = None
    block_hash: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="blockHash"), pydantic.Field(alias="blockHash")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
