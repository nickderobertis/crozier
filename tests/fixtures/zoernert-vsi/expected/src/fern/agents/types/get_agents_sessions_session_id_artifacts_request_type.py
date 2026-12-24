

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAgentsSessionsSessionIdArtifactsRequestType(enum.StrEnum):
    RESEARCH_REPORT = "research_report"
    EXECUTIVE_SUMMARY = "executive_summary"
    SOURCE_LIST = "source_list"
    ANALYSIS_RESULTS = "analysis_results"
    VISUALIZATION = "visualization"
    BIBLIOGRAPHY = "bibliography"

    def visit(
        self,
        research_report: typing.Callable[[], T_Result],
        executive_summary: typing.Callable[[], T_Result],
        source_list: typing.Callable[[], T_Result],
        analysis_results: typing.Callable[[], T_Result],
        visualization: typing.Callable[[], T_Result],
        bibliography: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAgentsSessionsSessionIdArtifactsRequestType.RESEARCH_REPORT:
            return research_report()
        if self is GetAgentsSessionsSessionIdArtifactsRequestType.EXECUTIVE_SUMMARY:
            return executive_summary()
        if self is GetAgentsSessionsSessionIdArtifactsRequestType.SOURCE_LIST:
            return source_list()
        if self is GetAgentsSessionsSessionIdArtifactsRequestType.ANALYSIS_RESULTS:
            return analysis_results()
        if self is GetAgentsSessionsSessionIdArtifactsRequestType.VISUALIZATION:
            return visualization()
        if self is GetAgentsSessionsSessionIdArtifactsRequestType.BIBLIOGRAPHY:
            return bibliography()
