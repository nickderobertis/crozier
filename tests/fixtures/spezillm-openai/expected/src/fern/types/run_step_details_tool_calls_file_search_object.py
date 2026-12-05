

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_step_details_tool_calls_file_search_object_file_search import (
    RunStepDetailsToolCallsFileSearchObjectFileSearch,
)


class RunStepDetailsToolCallsFileSearchObject(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The ID of the tool call object.
    """

    file_search: RunStepDetailsToolCallsFileSearchObjectFileSearch = pydantic.Field()
    """
    For now, this is always going to be an empty object.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
