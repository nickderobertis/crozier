

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .context_attribute import ContextAttribute
from .interaction import Interaction
from .search_quality_metadata import SearchQualityMetadata


class ItemMetadata(UniversalBaseModel):
    """
    Available metadata fields for the item.
    """

    container_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="containerName"),
        pydantic.Field(
            alias="containerName",
            description="The name of the container for this item. Deletion of the container item leads to automatic deletion of this item. Note: ACLs are not inherited from a container item. To provide ACL inheritance for an item, use the inheritAclFrom field. The maximum length is 1536 characters.",
        ),
    ] = None
    """
    The name of the container for this item. Deletion of the container item leads to automatic deletion of this item. Note: ACLs are not inherited from a container item. To provide ACL inheritance for an item, use the inheritAclFrom field. The maximum length is 1536 characters.
    """

    content_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentLanguage"),
        pydantic.Field(
            alias="contentLanguage",
            description='The BCP-47 language code for the item, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. The maximum length is 32 characters.',
        ),
    ] = None
    """
    The BCP-47 language code for the item, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. The maximum length is 32 characters.
    """

    context_attributes: typing_extensions.Annotated[
        typing.Optional[typing.List[ContextAttribute]],
        FieldMetadata(alias="contextAttributes"),
        pydantic.Field(
            alias="contextAttributes",
            description="A set of named attributes associated with the item. This can be used for influencing the ranking of the item based on the context in the request. The maximum number of elements is 10.",
        ),
    ] = None
    """
    A set of named attributes associated with the item. This can be used for influencing the ranking of the item based on the context in the request. The maximum number of elements is 10.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="The time when the item was created in the source repository."),
    ] = None
    """
    The time when the item was created in the source repository.
    """

    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hashing value provided by the API caller. This can be used with the items.push method to calculate modified state. The maximum length is 2048 characters.
    """

    interactions: typing.Optional[typing.List[Interaction]] = pydantic.Field(default=None)
    """
    A list of interactions for the item. Interactions are used to improve Search quality, but are not exposed to end users. The maximum number of elements is 1000.
    """

    keywords: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Additional keywords or phrases that should match the item. Used internally for user generated content. The maximum number of elements is 100. The maximum length is 8192 characters.
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(
            alias="mimeType",
            description="The original mime-type of ItemContent.content in the source repository. The maximum length is 256 characters.",
        ),
    ] = None
    """
    The original mime-type of ItemContent.content in the source repository. The maximum length is 256 characters.
    """

    object_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="objectType"),
        pydantic.Field(
            alias="objectType",
            description="The type of the item. This should correspond to the name of an object definition in the schema registered for the data source. For example, if the schema for the data source contains an object definition with name 'document', then item indexing requests for objects of that type should set objectType to 'document'. The maximum length is 256 characters.",
        ),
    ] = None
    """
    The type of the item. This should correspond to the name of an object definition in the schema registered for the data source. For example, if the schema for the data source contains an object definition with name 'document', then item indexing requests for objects of that type should set objectType to 'document'. The maximum length is 256 characters.
    """

    search_quality_metadata: typing_extensions.Annotated[
        typing.Optional[SearchQualityMetadata],
        FieldMetadata(alias="searchQualityMetadata"),
        pydantic.Field(alias="searchQualityMetadata", description="Additional search quality metadata of the item"),
    ] = None
    """
    Additional search quality metadata of the item
    """

    source_repository_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceRepositoryUrl"),
        pydantic.Field(
            alias="sourceRepositoryUrl",
            description="Link to the source repository serving the data. Seach results apply this link to the title. Whitespace or special characters may cause Cloud Seach result links to trigger a redirect notice; to avoid this, encode the URL. The maximum length is 2048 characters.",
        ),
    ] = None
    """
    Link to the source repository serving the data. Seach results apply this link to the title. Whitespace or special characters may cause Cloud Seach result links to trigger a redirect notice; to avoid this, encode the URL. The maximum length is 2048 characters.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the item. If given, this will be the displayed title of the Search result. The maximum length is 2048 characters.
    """

    update_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updateTime"),
        pydantic.Field(
            alias="updateTime", description="The time when the item was last modified in the source repository."
        ),
    ] = None
    """
    The time when the item was last modified in the source repository.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
