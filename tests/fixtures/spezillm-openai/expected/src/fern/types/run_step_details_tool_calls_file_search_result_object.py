

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_step_details_tool_calls_file_search_result_object_content_item import (
    RunStepDetailsToolCallsFileSearchResultObjectContentItem,
)


class RunStepDetailsToolCallsFileSearchResultObject(UniversalBaseModel):
    """
    A result instance of the file search.
    """

    file_id: str = pydantic.Field()
    """
    The ID of the file that result was found in.
    """

    file_name: str = pydantic.Field()
    """
    The name of the file that result was found in.
    """

    score: float = pydantic.Field()
    """
    The score of the result. All values must be a floating point number between 0 and 1.
    """

    content: typing.Optional[typing.List[RunStepDetailsToolCallsFileSearchResultObjectContentItem]] = pydantic.Field(
        default=None
    )
    """
    The content of the result that was found. The content is only included if requested via the include query parameter.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
