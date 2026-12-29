

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ToolType(enum.StrEnum):
    """
    The type of tool in the function call.
    """

    TOOL_TYPE_UNSPECIFIED = "TOOL_TYPE_UNSPECIFIED"
    GOOGLE_SEARCH_WEB = "GOOGLE_SEARCH_WEB"
    GOOGLE_SEARCH_IMAGE = "GOOGLE_SEARCH_IMAGE"
    URL_CONTEXT = "URL_CONTEXT"
    GOOGLE_MAPS = "GOOGLE_MAPS"
    FILE_SEARCH = "FILE_SEARCH"

    def visit(
        self,
        tool_type_unspecified: typing.Callable[[], T_Result],
        google_search_web: typing.Callable[[], T_Result],
        google_search_image: typing.Callable[[], T_Result],
        url_context: typing.Callable[[], T_Result],
        google_maps: typing.Callable[[], T_Result],
        file_search: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ToolType.TOOL_TYPE_UNSPECIFIED:
            return tool_type_unspecified()
        if self is ToolType.GOOGLE_SEARCH_WEB:
            return google_search_web()
        if self is ToolType.GOOGLE_SEARCH_IMAGE:
            return google_search_image()
        if self is ToolType.URL_CONTEXT:
            return url_context()
        if self is ToolType.GOOGLE_MAPS:
            return google_maps()
        if self is ToolType.FILE_SEARCH:
            return file_search()
