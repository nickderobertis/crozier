

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .g_suite_principal import GSuitePrincipal


class DataSource(UniversalBaseModel):
    """
    Datasource is a logical namespace for items to be indexed. All items must belong to a datasource. This is the prerequisite before items can be indexed into Cloud Search.
    """

    disable_modifications: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disableModifications"),
        pydantic.Field(
            alias="disableModifications",
            description="If true, sets the datasource to read-only mode. In read-only mode, the Indexing API rejects any requests to index or delete items in this source. Enabling read-only mode does not stop the processing of previously accepted data.",
        ),
    ] = None
    """
    If true, sets the datasource to read-only mode. In read-only mode, the Indexing API rejects any requests to index or delete items in this source. Enabling read-only mode does not stop the processing of previously accepted data.
    """

    disable_serving: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disableServing"),
        pydantic.Field(alias="disableServing", description="Disable serving any search or assist results."),
    ] = None
    """
    Disable serving any search or assist results.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description="Required. Display name of the datasource The maximum length is 300 characters.",
        ),
    ] = None
    """
    Required. Display name of the datasource The maximum length is 300 characters.
    """

    indexing_service_accounts: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="indexingServiceAccounts"),
        pydantic.Field(
            alias="indexingServiceAccounts", description="List of service accounts that have indexing access."
        ),
    ] = None
    """
    List of service accounts that have indexing access.
    """

    items_visibility: typing_extensions.Annotated[
        typing.Optional[typing.List[GSuitePrincipal]],
        FieldMetadata(alias="itemsVisibility"),
        pydantic.Field(
            alias="itemsVisibility",
            description="This field restricts visibility to items at the datasource level. Items within the datasource are restricted to the union of users and groups included in this field. Note that, this does not ensure access to a specific item, as users need to have ACL permissions on the contained items. This ensures a high level access on the entire datasource, and that the individual items are not shared outside this visibility.",
        ),
    ] = None
    """
    This field restricts visibility to items at the datasource level. Items within the datasource are restricted to the union of users and groups included in this field. Note that, this does not ensure access to a specific item, as users need to have ACL permissions on the contained items. This ensures a high level access on the entire datasource, and that the individual items are not shared outside this visibility.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the datasource resource. Format: datasources/{source_id}. The name is ignored when creating a datasource.
    """

    operation_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="operationIds"),
        pydantic.Field(
            alias="operationIds",
            description="IDs of the Long Running Operations (LROs) currently running for this schema.",
        ),
    ] = None
    """
    IDs of the Long Running Operations (LROs) currently running for this schema.
    """

    return_thumbnail_urls: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="returnThumbnailUrls"),
        pydantic.Field(
            alias="returnThumbnailUrls",
            description="Can a user request to get thumbnail URI for Items indexed in this data source.",
        ),
    ] = None
    """
    Can a user request to get thumbnail URI for Items indexed in this data source.
    """

    short_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shortName"),
        pydantic.Field(
            alias="shortName",
            description="A short name or alias for the source. This value will be used to match the 'source' operator. For example, if the short name is *<value>* then queries like *source:<value>* will only return results for this source. The value must be unique across all datasources. The value must only contain alphanumeric characters (a-zA-Z0-9). The value cannot start with 'google' and cannot be one of the following: mail, gmail, docs, drive, groups, sites, calendar, hangouts, gplus, keep, people, teams. Its maximum length is 32 characters.",
        ),
    ] = None
    """
    A short name or alias for the source. This value will be used to match the 'source' operator. For example, if the short name is *<value>* then queries like *source:<value>* will only return results for this source. The value must be unique across all datasources. The value must only contain alphanumeric characters (a-zA-Z0-9). The value cannot start with 'google' and cannot be one of the following: mail, gmail, docs, drive, groups, sites, calendar, hangouts, gplus, keep, people, teams. Its maximum length is 32 characters.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
