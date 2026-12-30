

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .push_item_type import PushItemType
from .repository_error import RepositoryError


class PushItem(UniversalBaseModel):
    """
    Represents an item to be pushed to the indexing queue.
    """

    content_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentHash"),
        pydantic.Field(
            alias="contentHash",
            description="Content hash of the item according to the repository. If specified, this is used to determine how to modify this item's status. Setting this field and the type field results in argument error. The maximum length is 2048 characters.",
        ),
    ] = None
    """
    Content hash of the item according to the repository. If specified, this is used to determine how to modify this item's status. Setting this field and the type field results in argument error. The maximum length is 2048 characters.
    """

    metadata_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="metadataHash"),
        pydantic.Field(
            alias="metadataHash",
            description="The metadata hash of the item according to the repository. If specified, this is used to determine how to modify this item's status. Setting this field and the type field results in argument error. The maximum length is 2048 characters.",
        ),
    ] = None
    """
    The metadata hash of the item according to the repository. If specified, this is used to determine how to modify this item's status. Setting this field and the type field results in argument error. The maximum length is 2048 characters.
    """

    payload: typing.Optional[str] = pydantic.Field(default=None)
    """
    Provides additional document state information for the connector, such as an alternate repository ID and other metadata. The maximum length is 8192 bytes.
    """

    queue: typing.Optional[str] = pydantic.Field(default=None)
    """
    Queue to which this item belongs. The `default` queue is chosen if this field is not specified. The maximum length is 512 characters.
    """

    repository_error: typing_extensions.Annotated[
        typing.Optional[RepositoryError],
        FieldMetadata(alias="repositoryError"),
        pydantic.Field(
            alias="repositoryError",
            description="Populate this field to store Connector or repository error details. This information is displayed in the Admin Console. This field may only be populated when the Type is REPOSITORY_ERROR.",
        ),
    ] = None
    """
    Populate this field to store Connector or repository error details. This information is displayed in the Admin Console. This field may only be populated when the Type is REPOSITORY_ERROR.
    """

    structured_data_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="structuredDataHash"),
        pydantic.Field(
            alias="structuredDataHash",
            description="Structured data hash of the item according to the repository. If specified, this is used to determine how to modify this item's status. Setting this field and the type field results in argument error. The maximum length is 2048 characters.",
        ),
    ] = None
    """
    Structured data hash of the item according to the repository. If specified, this is used to determine how to modify this item's status. Setting this field and the type field results in argument error. The maximum length is 2048 characters.
    """

    type: typing.Optional[PushItemType] = pydantic.Field(default=None)
    """
    The type of the push operation that defines the push behavior.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
