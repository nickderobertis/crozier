

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityDniDocPreviewRestrictionsFaviconDisplay(enum.StrEnum):
    """
    Whether the favicon for a given domain should be displayed. FAVICON_DISPLAY_UNSPECIFIED - Display the favicon DISABLE_FAVICON - the favicon should not be rendered by the feature
    """

    FAVICON_DISPLAY_UNSPECIFIED = "FAVICON_DISPLAY_UNSPECIFIED"
    DISABLE_FAVICON = "DISABLE_FAVICON"

    def visit(
        self, favicon_display_unspecified: typing.Callable[[], T_Result], disable_favicon: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is QualityDniDocPreviewRestrictionsFaviconDisplay.FAVICON_DISPLAY_UNSPECIFIED:
            return favicon_display_unspecified()
        if self is QualityDniDocPreviewRestrictionsFaviconDisplay.DISABLE_FAVICON:
            return disable_favicon()
