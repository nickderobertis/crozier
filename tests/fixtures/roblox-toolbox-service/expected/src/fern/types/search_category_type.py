

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SearchCategoryType(enum.StrEnum):
    """
    This represents a "subset" of Toolbox.Service.CategoryType options and represent the full set
    of "categories" (or asset types) that can be searched upon from the toolbox search API.
    """

    AUDIO = "Audio"
    MODEL = "Model"
    DECAL = "Decal"
    PLUGIN = "Plugin"
    MESH_PART = "MeshPart"
    VIDEO = "Video"
    FONT_FAMILY = "FontFamily"

    def visit(
        self,
        audio: typing.Callable[[], T_Result],
        model: typing.Callable[[], T_Result],
        decal: typing.Callable[[], T_Result],
        plugin: typing.Callable[[], T_Result],
        mesh_part: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        font_family: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SearchCategoryType.AUDIO:
            return audio()
        if self is SearchCategoryType.MODEL:
            return model()
        if self is SearchCategoryType.DECAL:
            return decal()
        if self is SearchCategoryType.PLUGIN:
            return plugin()
        if self is SearchCategoryType.MESH_PART:
            return mesh_part()
        if self is SearchCategoryType.VIDEO:
            return video()
        if self is SearchCategoryType.FONT_FAMILY:
            return font_family()
