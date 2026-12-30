

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchLocationLocationSource(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    METADATA = "METADATA"
    WEBREF = "WEBREF"
    NAME = "NAME"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        metadata: typing.Callable[[], T_Result],
        webref: typing.Callable[[], T_Result],
        name: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchLocationLocationSource.UNKNOWN:
            return unknown()
        if self is ResearchScienceSearchLocationLocationSource.METADATA:
            return metadata()
        if self is ResearchScienceSearchLocationLocationSource.WEBREF:
            return webref()
        if self is ResearchScienceSearchLocationLocationSource.NAME:
            return name()
