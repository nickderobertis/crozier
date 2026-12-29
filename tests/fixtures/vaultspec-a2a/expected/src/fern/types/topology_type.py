

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyType(enum.StrEnum):
    """
    Supported graph topology types.

    Uses enum membership instead of string comparison.
    """

    STAR = "star"
    PIPELINE = "pipeline"
    PIPELINE_LOOP = "pipeline_loop"
    RESEARCH_ADR = "research_adr"

    def visit(
        self,
        star: typing.Callable[[], T_Result],
        pipeline: typing.Callable[[], T_Result],
        pipeline_loop: typing.Callable[[], T_Result],
        research_adr: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TopologyType.STAR:
            return star()
        if self is TopologyType.PIPELINE:
            return pipeline()
        if self is TopologyType.PIPELINE_LOOP:
            return pipeline_loop()
        if self is TopologyType.RESEARCH_ADR:
            return research_adr()
