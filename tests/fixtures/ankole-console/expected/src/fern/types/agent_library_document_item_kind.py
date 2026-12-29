

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentLibraryDocumentItemKind(enum.StrEnum):
    MISSION = "mission"
    SOUL = "soul"
    DESIGN = "design"
    CONFIDENTIALITY_POLICY = "confidentiality_policy"

    def visit(
        self,
        mission: typing.Callable[[], T_Result],
        soul: typing.Callable[[], T_Result],
        design: typing.Callable[[], T_Result],
        confidentiality_policy: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AgentLibraryDocumentItemKind.MISSION:
            return mission()
        if self is AgentLibraryDocumentItemKind.SOUL:
            return soul()
        if self is AgentLibraryDocumentItemKind.DESIGN:
            return design()
        if self is AgentLibraryDocumentItemKind.CONFIDENTIALITY_POLICY:
            return confidentiality_policy()
