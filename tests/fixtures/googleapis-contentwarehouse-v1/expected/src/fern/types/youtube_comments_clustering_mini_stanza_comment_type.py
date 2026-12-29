

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class YoutubeCommentsClusteringMiniStanzaCommentType(enum.StrEnum):
    """
    Whether the comment is on a video, post, or other product.
    """

    UNKNOWN_PRODUCT_TYPE = "UNKNOWN_PRODUCT_TYPE"
    UNSUPPORTED_PRODUCT_TYPE = "UNSUPPORTED_PRODUCT_TYPE"
    YT_VIDEO_COMMENT = "YT_VIDEO_COMMENT"
    YT_CHANNEL_DISCUSSION = "YT_CHANNEL_DISCUSSION"
    YT_BACKSTAGE_COMMENT = "YT_BACKSTAGE_COMMENT"
    YT_LIVE_CHAT = "YT_LIVE_CHAT"
    YT_LIVE_CHAT_CONFIG = "YT_LIVE_CHAT_CONFIG"
    YT_CHANNEL_CONFIG = "YT_CHANNEL_CONFIG"
    YT_POST_COMMENT = "YT_POST_COMMENT"

    def visit(
        self,
        unknown_product_type: typing.Callable[[], T_Result],
        unsupported_product_type: typing.Callable[[], T_Result],
        yt_video_comment: typing.Callable[[], T_Result],
        yt_channel_discussion: typing.Callable[[], T_Result],
        yt_backstage_comment: typing.Callable[[], T_Result],
        yt_live_chat: typing.Callable[[], T_Result],
        yt_live_chat_config: typing.Callable[[], T_Result],
        yt_channel_config: typing.Callable[[], T_Result],
        yt_post_comment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is YoutubeCommentsClusteringMiniStanzaCommentType.UNKNOWN_PRODUCT_TYPE:
            return unknown_product_type()
        if self is YoutubeCommentsClusteringMiniStanzaCommentType.UNSUPPORTED_PRODUCT_TYPE:
            return unsupported_product_type()
        if self is YoutubeCommentsClusteringMiniStanzaCommentType.YT_VIDEO_COMMENT:
            return yt_video_comment()
        if self is YoutubeCommentsClusteringMiniStanzaCommentType.YT_CHANNEL_DISCUSSION:
            return yt_channel_discussion()
        if self is YoutubeCommentsClusteringMiniStanzaCommentType.YT_BACKSTAGE_COMMENT:
            return yt_backstage_comment()
        if self is YoutubeCommentsClusteringMiniStanzaCommentType.YT_LIVE_CHAT:
            return yt_live_chat()
        if self is YoutubeCommentsClusteringMiniStanzaCommentType.YT_LIVE_CHAT_CONFIG:
            return yt_live_chat_config()
        if self is YoutubeCommentsClusteringMiniStanzaCommentType.YT_CHANNEL_CONFIG:
            return yt_channel_config()
        if self is YoutubeCommentsClusteringMiniStanzaCommentType.YT_POST_COMMENT:
            return yt_post_comment()
