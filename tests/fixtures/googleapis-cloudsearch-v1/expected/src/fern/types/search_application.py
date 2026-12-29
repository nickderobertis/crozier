

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .data_source_restriction import DataSourceRestriction
from .facet_options import FacetOptions
from .query_interpretation_config import QueryInterpretationConfig
from .scoring_config import ScoringConfig
from .sort_options import SortOptions
from .source_config import SourceConfig


class SearchApplication(UniversalBaseModel):
    """
    SearchApplication
    """

    data_source_restrictions: typing_extensions.Annotated[
        typing.Optional[typing.List[DataSourceRestriction]],
        FieldMetadata(alias="dataSourceRestrictions"),
        pydantic.Field(
            alias="dataSourceRestrictions",
            description="Retrictions applied to the configurations. The maximum number of elements is 10.",
        ),
    ] = None
    """
    Retrictions applied to the configurations. The maximum number of elements is 10.
    """

    default_facet_options: typing_extensions.Annotated[
        typing.Optional[typing.List[FacetOptions]],
        FieldMetadata(alias="defaultFacetOptions"),
        pydantic.Field(
            alias="defaultFacetOptions",
            description="The default fields for returning facet results. The sources specified here also have been included in data_source_restrictions above.",
        ),
    ] = None
    """
    The default fields for returning facet results. The sources specified here also have been included in data_source_restrictions above.
    """

    default_sort_options: typing_extensions.Annotated[
        typing.Optional[SortOptions],
        FieldMetadata(alias="defaultSortOptions"),
        pydantic.Field(alias="defaultSortOptions", description="The default options for sorting the search results"),
    ] = None
    """
    The default options for sorting the search results
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description="Display name of the Search Application. The maximum length is 300 characters.",
        ),
    ] = None
    """
    Display name of the Search Application. The maximum length is 300 characters.
    """

    enable_audit_log: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableAuditLog"),
        pydantic.Field(
            alias="enableAuditLog",
            description="Indicates whether audit logging is on/off for requests made for the search application in query APIs.",
        ),
    ] = None
    """
    Indicates whether audit logging is on/off for requests made for the search application in query APIs.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the Search Application. Format: searchapplications/{application_id}.
    """

    operation_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="operationIds"),
        pydantic.Field(
            alias="operationIds",
            description="Output only. IDs of the Long Running Operations (LROs) currently running for this schema. Output only field.",
        ),
    ] = None
    """
    Output only. IDs of the Long Running Operations (LROs) currently running for this schema. Output only field.
    """

    query_interpretation_config: typing_extensions.Annotated[
        typing.Optional[QueryInterpretationConfig],
        FieldMetadata(alias="queryInterpretationConfig"),
        pydantic.Field(alias="queryInterpretationConfig", description="The default options for query interpretation"),
    ] = None
    """
    The default options for query interpretation
    """

    return_result_thumbnail_urls: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="returnResultThumbnailUrls"),
        pydantic.Field(
            alias="returnResultThumbnailUrls",
            description="With each result we should return the URI for its thumbnail (when applicable)",
        ),
    ] = None
    """
    With each result we should return the URI for its thumbnail (when applicable)
    """

    scoring_config: typing_extensions.Annotated[
        typing.Optional[ScoringConfig],
        FieldMetadata(alias="scoringConfig"),
        pydantic.Field(alias="scoringConfig", description="Configuration for ranking results."),
    ] = None
    """
    Configuration for ranking results.
    """

    source_config: typing_extensions.Annotated[
        typing.Optional[typing.List[SourceConfig]],
        FieldMetadata(alias="sourceConfig"),
        pydantic.Field(
            alias="sourceConfig", description="Configuration for a sources specified in data_source_restrictions."
        ),
    ] = None
    """
    Configuration for a sources specified in data_source_restrictions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(SearchApplication)
