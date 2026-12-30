

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewAuthoringTool(enum.StrEnum):
    AUTHORING_TOOL_UNKNOWN = "AUTHORING_TOOL_UNKNOWN"
    AUTHORING_TOOL_GWD = "AUTHORING_TOOL_GWD"

    def visit(
        self, authoring_tool_unknown: typing.Callable[[], T_Result], authoring_tool_gwd: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is VideoMediaOverviewAuthoringTool.AUTHORING_TOOL_UNKNOWN:
            return authoring_tool_unknown()
        if self is VideoMediaOverviewAuthoringTool.AUTHORING_TOOL_GWD:
            return authoring_tool_gwd()
