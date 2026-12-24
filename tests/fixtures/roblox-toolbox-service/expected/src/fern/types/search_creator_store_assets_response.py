

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .creator_store_asset import CreatorStoreAsset
from .query_facets import QueryFacets


class SearchCreatorStoreAssetsResponse(UniversalBaseModel):
    """
    The response for the SearchCreatorStoreAssets endpoint.
    """

    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(alias="nextPageToken", description="The page token to view the next page of results."),
    ] = None
    """
    The page token to view the next page of results.
    """

    query_facets: typing_extensions.Annotated[
        typing.Optional[QueryFacets],
        FieldMetadata(alias="queryFacets"),
        pydantic.Field(alias="queryFacets", description="The applied and available facets of a query."),
    ] = None
    """
    The applied and available facets of a query.
    """

    creator_store_assets: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Optional[CreatorStoreAsset]]],
        FieldMetadata(alias="creatorStoreAssets"),
        pydantic.Field(
            alias="creatorStoreAssets", description="The list of creator store assets returned by the search query."
        ),
    ] = None
    """
    The list of creator store assets returned by the search query.
    """

    total_results: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalResults"),
        pydantic.Field(alias="totalResults", description="The total number of results for the given search query."),
    ] = None
    """
    The total number of results for the given search query.
    """

    filtered_keyword: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="filteredKeyword"),
        pydantic.Field(
            alias="filteredKeyword",
            description="The filtered keyword that was used to search for assets, if applicable.",
        ),
    ] = None
    """
    The filtered keyword that was used to search for assets, if applicable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
