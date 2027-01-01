

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_entity_response import MediaEntityResponse
from .token_collection_response import TokenCollectionResponse
from .token_ownership_response_blockchain_descriptor import TokenOwnershipResponseBlockchainDescriptor


class TokenOwnershipResponse(UniversalBaseModel):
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

    balance: str
    vault_account_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="vaultAccountId"), pydantic.Field(alias="vaultAccountId")
    ]
    ownership_start_time: typing_extensions.Annotated[
        float, FieldMetadata(alias="ownershipStartTime"), pydantic.Field(alias="ownershipStartTime")
    ]
    ownership_last_update_time: typing_extensions.Annotated[
        float, FieldMetadata(alias="ownershipLastUpdateTime"), pydantic.Field(alias="ownershipLastUpdateTime")
    ]
    blockchain_descriptor: typing_extensions.Annotated[
        TokenOwnershipResponseBlockchainDescriptor,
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
