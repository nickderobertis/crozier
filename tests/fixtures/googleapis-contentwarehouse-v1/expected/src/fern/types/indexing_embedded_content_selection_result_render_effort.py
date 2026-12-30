

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingEmbeddedContentSelectionResultRenderEffort(enum.StrEnum):
    RENDER_NONE = "RENDER_NONE"
    RENDER_SKIP = "RENDER_SKIP"
    RENDER_TRIVIAL = "RENDER_TRIVIAL"
    RENDER_LIGHT = "RENDER_LIGHT"
    RENDER_CONTROL = "RENDER_CONTROL"
    RENDER_FULL = "RENDER_FULL"
    RENDER_FORCE = "RENDER_FORCE"
    RENDER_REJECT = "RENDER_REJECT"

    def visit(
        self,
        render_none: typing.Callable[[], T_Result],
        render_skip: typing.Callable[[], T_Result],
        render_trivial: typing.Callable[[], T_Result],
        render_light: typing.Callable[[], T_Result],
        render_control: typing.Callable[[], T_Result],
        render_full: typing.Callable[[], T_Result],
        render_force: typing.Callable[[], T_Result],
        render_reject: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingEmbeddedContentSelectionResultRenderEffort.RENDER_NONE:
            return render_none()
        if self is IndexingEmbeddedContentSelectionResultRenderEffort.RENDER_SKIP:
            return render_skip()
        if self is IndexingEmbeddedContentSelectionResultRenderEffort.RENDER_TRIVIAL:
            return render_trivial()
        if self is IndexingEmbeddedContentSelectionResultRenderEffort.RENDER_LIGHT:
            return render_light()
        if self is IndexingEmbeddedContentSelectionResultRenderEffort.RENDER_CONTROL:
            return render_control()
        if self is IndexingEmbeddedContentSelectionResultRenderEffort.RENDER_FULL:
            return render_full()
        if self is IndexingEmbeddedContentSelectionResultRenderEffort.RENDER_FORCE:
            return render_force()
        if self is IndexingEmbeddedContentSelectionResultRenderEffort.RENDER_REJECT:
            return render_reject()
