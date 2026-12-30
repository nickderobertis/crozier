

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialCommonSegmentType(enum.StrEnum):
    """
    Type of Segment.
    """

    TEXT = "TEXT"
    LINE_BREAK = "LINE_BREAK"
    LINK = "LINK"
    USER_MENTION = "USER_MENTION"
    ALL_USER_MENTION = "ALL_USER_MENTION"
    HASHTAG = "HASHTAG"
    SEARCH_LINK = "SEARCH_LINK"

    def visit(
        self,
        text: typing.Callable[[], T_Result],
        line_break: typing.Callable[[], T_Result],
        link: typing.Callable[[], T_Result],
        user_mention: typing.Callable[[], T_Result],
        all_user_mention: typing.Callable[[], T_Result],
        hashtag: typing.Callable[[], T_Result],
        search_link: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialCommonSegmentType.TEXT:
            return text()
        if self is SocialCommonSegmentType.LINE_BREAK:
            return line_break()
        if self is SocialCommonSegmentType.LINK:
            return link()
        if self is SocialCommonSegmentType.USER_MENTION:
            return user_mention()
        if self is SocialCommonSegmentType.ALL_USER_MENTION:
            return all_user_mention()
        if self is SocialCommonSegmentType.HASHTAG:
            return hashtag()
        if self is SocialCommonSegmentType.SEARCH_LINK:
            return search_link()
