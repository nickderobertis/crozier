

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .collection_ownership_response_blockchain_descriptor import CollectionOwnershipResponseBlockchainDescriptor


class CollectionOwnershipResponse(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Fireblocks collection id
    """

    name: str = pydantic.Field()
    """
    Collection name
    """

    symbol: str = pydantic.Field()
    """
    Collection symbol
    """

    standard: typing.Optional[str] = pydantic.Field(default=None)
    """
    Collection contract standard
    """

    blockchain_descriptor: typing_extensions.Annotated[
        CollectionOwnershipResponseBlockchainDescriptor,
        FieldMetadata(alias="blockchainDescriptor"),
        pydantic.Field(alias="blockchainDescriptor", description="Collection's blockchain"),
    ]
    """
    Collection's blockchain
    """

    contract_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contractAddress"),
        pydantic.Field(alias="contractAddress", description="Collection contract standard"),
    ] = None
    """
    Collection contract standard
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
