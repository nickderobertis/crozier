

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_step_details_tool_calls_file_search_result_object_content_item_type import (
    RunStepDetailsToolCallsFileSearchResultObjectContentItemType,
)


class RunStepDetailsToolCallsFileSearchResultObjectContentItem(UniversalBaseModel):
    type: typing.Optional[RunStepDetailsToolCallsFileSearchResultObjectContentItemType] = pydantic.Field(default=None)
    """
    The type of the content.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text content of the file.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
