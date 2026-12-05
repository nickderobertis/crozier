

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_step_details_tool_calls_file_search_ranking_options_object import (
    RunStepDetailsToolCallsFileSearchRankingOptionsObject,
)
from .run_step_details_tool_calls_file_search_result_object import RunStepDetailsToolCallsFileSearchResultObject


class RunStepDetailsToolCallsFileSearchObjectFileSearch(UniversalBaseModel):
    """
    For now, this is always going to be an empty object.
    """

    ranking_options: typing.Optional[RunStepDetailsToolCallsFileSearchRankingOptionsObject] = None
    results: typing.Optional[typing.List[RunStepDetailsToolCallsFileSearchResultObject]] = pydantic.Field(default=None)
    """
    The results of the file search.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
