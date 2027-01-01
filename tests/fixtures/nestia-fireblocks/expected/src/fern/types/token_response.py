

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_entity_response import MediaEntityResponse
from .token_collection_response import TokenCollectionResponse
from .token_response_blockchain_descriptor import TokenResponseBlockchainDescriptor


class TokenResponse(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The Fireblocks NFT asset id
    """

    token_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="tokenId"),
        pydantic.Field(alias="tokenId", description="Token id within the contract/collection"),
    ]
    """
    Token id within the contract/collection
    """

    standard: str = pydantic.Field()
    """
    ERC721 / ERC1155
    """

    metadata_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="metadataURI"),
        pydantic.Field(alias="metadataURI", description="URL of the original token JSON metadata"),
    ] = None
    """
    URL of the original token JSON metadata
    """

    cached_metadata_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cachedMetadataURI"),
        pydantic.Field(alias="cachedMetadataURI", description="URL of the cached token JSON metadata"),
    ] = None
    """
    URL of the cached token JSON metadata
    """

    media: typing.List[MediaEntityResponse] = pydantic.Field()
    """
    Media items extracted from metadata JSON
    """

    collection: typing.Optional[TokenCollectionResponse] = pydantic.Field(default=None)
    """
    Parent collection information
    """

    blockchain_descriptor: typing_extensions.Annotated[
        TokenResponseBlockchainDescriptor,
        FieldMetadata(alias="blockchainDescriptor"),
        pydantic.Field(alias="blockchainDescriptor"),
    ]
    description: str
    name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
