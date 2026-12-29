

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class YoutubeBackstageSuperVodCommentInfoVersion(enum.StrEnum):
    """
    Which version of experiment this Super Thanks comment is posted in.
    """

    UNSPECIFIED_VERSION = "UNSPECIFIED_VERSION"
    V1DEFAULT_MESSAGE = "V1_DEFAULT_MESSAGE"
    V2DECORATED_DEFAULT_MESSAGE = "V2_DECORATED_DEFAULT_MESSAGE"
    V3USER_GENERATED_MESSAGE = "V3_USER_GENERATED_MESSAGE"

    def visit(
        self,
        unspecified_version: typing.Callable[[], T_Result],
        v1default_message: typing.Callable[[], T_Result],
        v2decorated_default_message: typing.Callable[[], T_Result],
        v3user_generated_message: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is YoutubeBackstageSuperVodCommentInfoVersion.UNSPECIFIED_VERSION:
            return unspecified_version()
        if self is YoutubeBackstageSuperVodCommentInfoVersion.V1DEFAULT_MESSAGE:
            return v1default_message()
        if self is YoutubeBackstageSuperVodCommentInfoVersion.V2DECORATED_DEFAULT_MESSAGE:
            return v2decorated_default_message()
        if self is YoutubeBackstageSuperVodCommentInfoVersion.V3USER_GENERATED_MESSAGE:
            return v3user_generated_message()
