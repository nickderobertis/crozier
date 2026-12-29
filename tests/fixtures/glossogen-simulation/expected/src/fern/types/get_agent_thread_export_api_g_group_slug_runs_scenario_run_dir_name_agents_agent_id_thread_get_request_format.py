

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetAgentThreadExportApiGGroupSlugRunsScenarioRunDirNameAgentsAgentIdThreadGetRequestFormat(enum.StrEnum):
    ANTHROPIC = "anthropic"
    OPENAI = "openai"

    def visit(self, anthropic: typing.Callable[[], T_Result], openai: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetAgentThreadExportApiGGroupSlugRunsScenarioRunDirNameAgentsAgentIdThreadGetRequestFormat.ANTHROPIC:
            return anthropic()
        if self is GetAgentThreadExportApiGGroupSlugRunsScenarioRunDirNameAgentsAgentIdThreadGetRequestFormat.OPENAI:
            return openai()
