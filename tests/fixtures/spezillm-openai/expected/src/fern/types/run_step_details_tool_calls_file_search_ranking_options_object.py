

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_step_details_tool_calls_file_search_ranking_options_object_ranker import (
    RunStepDetailsToolCallsFileSearchRankingOptionsObjectRanker,
)


class RunStepDetailsToolCallsFileSearchRankingOptionsObject(UniversalBaseModel):
    """
    The ranking options for the file search.
    """

    ranker: RunStepDetailsToolCallsFileSearchRankingOptionsObjectRanker = pydantic.Field()
    """
    The ranker used for the file search.
    """

    score_threshold: float = pydantic.Field()
    """
    The score threshold for the file search. All values must be a floating point number between 0 and 1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
