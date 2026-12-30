

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRegionsImageRegionRenderType(enum.StrEnum):
    UNSET = "UNSET"
    DONT_RENDER = "DONT_RENDER"
    RENDER_ONLY_BOUNDING_BOX = "RENDER_ONLY_BOUNDING_BOX"
    RENDER_BOUNDING_BOX_AND_PRIMARY_LABEL = "RENDER_BOUNDING_BOX_AND_PRIMARY_LABEL"

    def visit(
        self,
        unset: typing.Callable[[], T_Result],
        dont_render: typing.Callable[[], T_Result],
        render_only_bounding_box: typing.Callable[[], T_Result],
        render_bounding_box_and_primary_label: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRegionsImageRegionRenderType.UNSET:
            return unset()
        if self is ImageRegionsImageRegionRenderType.DONT_RENDER:
            return dont_render()
        if self is ImageRegionsImageRegionRenderType.RENDER_ONLY_BOUNDING_BOX:
            return render_only_bounding_box()
        if self is ImageRegionsImageRegionRenderType.RENDER_BOUNDING_BOX_AND_PRIMARY_LABEL:
            return render_bounding_box_and_primary_label()
