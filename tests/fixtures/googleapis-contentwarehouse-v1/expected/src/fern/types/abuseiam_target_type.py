

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamTargetType(enum.StrEnum):
    MESSAGE_ID = "MESSAGE_ID"
    CHUNK_ID = "CHUNK_ID"
    IMAGE_URL = "IMAGE_URL"
    URL = "URL"
    USER_ID = "USER_ID"
    IP = "IP"
    SITE = "SITE"
    SITEDOMAIN = "SITEDOMAIN"
    ENTITY_ID = "ENTITY_ID"
    PERFECT_STREAM_ID = "PERFECT_STREAM_ID"
    ACTIVITY_ID = "ACTIVITY_ID"
    COMMENT_ID = "COMMENT_ID"
    AD_ID = "AD_ID"
    TEXT = "TEXT"
    TEXT_FRAGMENT = "TEXT_FRAGMENT"
    CLUSTER_MEMBER_ID = "CLUSTER_MEMBER_ID"
    EMBED_ID = "EMBED_ID"
    ANDROID_ID = "ANDROID_ID"

    def visit(
        self,
        message_id: typing.Callable[[], T_Result],
        chunk_id: typing.Callable[[], T_Result],
        image_url: typing.Callable[[], T_Result],
        url: typing.Callable[[], T_Result],
        user_id: typing.Callable[[], T_Result],
        ip: typing.Callable[[], T_Result],
        site: typing.Callable[[], T_Result],
        sitedomain: typing.Callable[[], T_Result],
        entity_id: typing.Callable[[], T_Result],
        perfect_stream_id: typing.Callable[[], T_Result],
        activity_id: typing.Callable[[], T_Result],
        comment_id: typing.Callable[[], T_Result],
        ad_id: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        text_fragment: typing.Callable[[], T_Result],
        cluster_member_id: typing.Callable[[], T_Result],
        embed_id: typing.Callable[[], T_Result],
        android_id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AbuseiamTargetType.MESSAGE_ID:
            return message_id()
        if self is AbuseiamTargetType.CHUNK_ID:
            return chunk_id()
        if self is AbuseiamTargetType.IMAGE_URL:
            return image_url()
        if self is AbuseiamTargetType.URL:
            return url()
        if self is AbuseiamTargetType.USER_ID:
            return user_id()
        if self is AbuseiamTargetType.IP:
            return ip()
        if self is AbuseiamTargetType.SITE:
            return site()
        if self is AbuseiamTargetType.SITEDOMAIN:
            return sitedomain()
        if self is AbuseiamTargetType.ENTITY_ID:
            return entity_id()
        if self is AbuseiamTargetType.PERFECT_STREAM_ID:
            return perfect_stream_id()
        if self is AbuseiamTargetType.ACTIVITY_ID:
            return activity_id()
        if self is AbuseiamTargetType.COMMENT_ID:
            return comment_id()
        if self is AbuseiamTargetType.AD_ID:
            return ad_id()
        if self is AbuseiamTargetType.TEXT:
            return text()
        if self is AbuseiamTargetType.TEXT_FRAGMENT:
            return text_fragment()
        if self is AbuseiamTargetType.CLUSTER_MEMBER_ID:
            return cluster_member_id()
        if self is AbuseiamTargetType.EMBED_ID:
            return embed_id()
        if self is AbuseiamTargetType.ANDROID_ID:
            return android_id()
