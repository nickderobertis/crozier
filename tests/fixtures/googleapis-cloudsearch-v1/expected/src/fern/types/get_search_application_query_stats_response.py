

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .search_application_query_stats import SearchApplicationQueryStats


class GetSearchApplicationQueryStatsResponse(UniversalBaseModel):
    """
    Response format for getting query stats for a search application between given dates.
    """

    stats: typing.Optional[typing.List[SearchApplicationQueryStats]] = pydantic.Field(default=None)
    """
    Query stats per date for a search application.
    """

    total_query_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="totalQueryCount"),
        pydantic.Field(
            alias="totalQueryCount",
            description="Total successful query count (status code 200) for the given date range.",
        ),
    ] = None
    """
    Total successful query count (status code 200) for the given date range.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
