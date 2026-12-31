

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .document_search_result_doc_type import DocumentSearchResultDocType
from .document_search_result_source_type import DocumentSearchResultSourceType
from .document_search_result_visibility import DocumentSearchResultVisibility
from .search_result import SearchResult


class DocumentSearchResult(SearchResult):
    doc_type: typing_extensions.Annotated[
        typing.Optional[DocumentSearchResultDocType], FieldMetadata(alias="docType"), pydantic.Field(alias="docType")
    ] = None
    summary: typing.Optional[str] = None
    source_type: typing_extensions.Annotated[
        typing.Optional[DocumentSearchResultSourceType],
        FieldMetadata(alias="sourceType"),
        pydantic.Field(alias="sourceType"),
    ] = None
    source_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceUrl"), pydantic.Field(alias="sourceUrl")
    ] = None
    other_type_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="otherTypeName"), pydantic.Field(alias="otherTypeName")
    ] = None
    visibility: typing.Optional[DocumentSearchResultVisibility] = None
    api_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiName"),
        pydantic.Field(alias="apiName", description="The name of the associated API"),
    ] = None
    """
    The name of the associated API
    """

    api_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiVersion"),
        pydantic.Field(alias="apiVersion", description="The version of the associated API"),
    ] = None
    """
    The version of the associated API
    """

    api_provider: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="apiProvider"), pydantic.Field(alias="apiProvider")
    ] = None
    api_uuid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="apiUUID"), pydantic.Field(alias="apiUUID")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
