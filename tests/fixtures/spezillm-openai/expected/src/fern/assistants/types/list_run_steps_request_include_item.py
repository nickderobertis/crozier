

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListRunStepsRequestIncludeItem(enum.StrEnum):
    STEP_DETAILS_TOOL_CALLS_FILE_SEARCH_RESULTS_CONTENT = "step_details.tool_calls[*].file_search.results[*].content"

    def visit(self, step_details_tool_calls_file_search_results_content: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListRunStepsRequestIncludeItem.STEP_DETAILS_TOOL_CALLS_FILE_SEARCH_RESULTS_CONTENT:
            return step_details_tool_calls_file_search_results_content()
