

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .generated_search_queries import GeneratedSearchQueries
from .judgment_result import JudgmentResult
from .resource_card import ResourceCard
from .source_error import SourceError


class JudgedSearchResponse(UniversalBaseModel):
    """
    Extends SearchResponse with judgment data for the top results.
    """

    query: str
    preset_id: str
    total_results: int
    counts_by_source: typing.Dict[str, int]
    results: typing.List[ResourceCard]
    errors: typing.List[SourceError]
    generated_queries: typing.Optional[GeneratedSearchQueries] = None
    judgments: typing.Optional[typing.List[JudgmentResult]] = None
    search_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Opaque ID for Phase 2 per-resource evaluation requests.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
