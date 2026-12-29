

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickCardMetadataRenderMode(enum.StrEnum):
    """
    Render mode.
    """

    UNKNOWN_RENDER = "UNKNOWN_RENDER"
    COLLAPSED = "COLLAPSED"
    EXPANDED = "EXPANDED"

    def visit(
        self,
        unknown_render: typing.Callable[[], T_Result],
        collapsed: typing.Callable[[], T_Result],
        expanded: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickCardMetadataRenderMode.UNKNOWN_RENDER:
            return unknown_render()
        if self is EnterpriseTopazSidekickCardMetadataRenderMode.COLLAPSED:
            return collapsed()
        if self is EnterpriseTopazSidekickCardMetadataRenderMode.EXPANDED:
            return expanded()
