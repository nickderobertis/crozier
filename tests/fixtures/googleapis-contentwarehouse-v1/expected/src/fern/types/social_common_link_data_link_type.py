

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialCommonLinkDataLinkType(enum.StrEnum):
    """
    LinkType is an optional field that provides additional information regarding link target. For example, link type can be identified as the SELF_LINK when the request was executed from the same link as the link target.
    """

    UNKNOWN_LINK_TYPE = "UNKNOWN_LINK_TYPE"
    SELF_LINK = "SELF_LINK"

    def visit(
        self, unknown_link_type: typing.Callable[[], T_Result], self_link: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is SocialCommonLinkDataLinkType.UNKNOWN_LINK_TYPE:
            return unknown_link_type()
        if self is SocialCommonLinkDataLinkType.SELF_LINK:
            return self_link()
