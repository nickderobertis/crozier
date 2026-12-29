

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialCommonLinkDataAttachmentRenderHint(enum.StrEnum):
    """
    The hint to use when rendering the associated attachment. Ignored if there is no associated attachment.
    """

    ATTACHMENT_RENDER_HINT_UNKNOWN = "ATTACHMENT_RENDER_HINT_UNKNOWN"
    ATTACHMENT_RENDER_HINT_AFTER = "ATTACHMENT_RENDER_HINT_AFTER"
    ATTACHMENT_RENDER_HINT_INTERLEAVED = "ATTACHMENT_RENDER_HINT_INTERLEAVED"

    def visit(
        self,
        attachment_render_hint_unknown: typing.Callable[[], T_Result],
        attachment_render_hint_after: typing.Callable[[], T_Result],
        attachment_render_hint_interleaved: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialCommonLinkDataAttachmentRenderHint.ATTACHMENT_RENDER_HINT_UNKNOWN:
            return attachment_render_hint_unknown()
        if self is SocialCommonLinkDataAttachmentRenderHint.ATTACHMENT_RENDER_HINT_AFTER:
            return attachment_render_hint_after()
        if self is SocialCommonLinkDataAttachmentRenderHint.ATTACHMENT_RENDER_HINT_INTERLEAVED:
            return attachment_render_hint_interleaved()
