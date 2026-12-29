

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .comment_service_v1comment_author_type import CommentServiceV1CommentAuthorType
from .comment_service_v1comment_content_type import CommentServiceV1CommentContentType
from .comment_service_v1comment_status import CommentServiceV1CommentStatus


class CommentServiceV1Comment(UniversalBaseModel):
    """
    评论
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    评论ID
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[CommentServiceV1CommentContentType],
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="内容类型"),
    ] = None
    """
    内容类型
    """

    object_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="objectId"), pydantic.Field(alias="objectId", description="对象ID")
    ] = None
    """
    对象ID
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    评论内容
    """

    author_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="authorId"),
        pydantic.Field(alias="authorId", description="评论作者ID，0表示游客"),
    ] = None
    """
    评论作者ID，0表示游客
    """

    author_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="authorName"),
        pydantic.Field(alias="authorName", description="评论作者名称（游客填写）"),
    ] = None
    """
    评论作者名称（游客填写）
    """

    author_email: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="authorEmail"),
        pydantic.Field(alias="authorEmail", description="评论作者邮箱（游客填写）"),
    ] = None
    """
    评论作者邮箱（游客填写）
    """

    author_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="authorUrl"),
        pydantic.Field(alias="authorUrl", description="评论作者网址（游客填写）"),
    ] = None
    """
    评论作者网址（游客填写）
    """

    author_type: typing_extensions.Annotated[
        typing.Optional[CommentServiceV1CommentAuthorType],
        FieldMetadata(alias="authorType"),
        pydantic.Field(alias="authorType", description="作者类型（用于前端高亮管理员回复）"),
    ] = None
    """
    作者类型（用于前端高亮管理员回复）
    """

    status: typing.Optional[CommentServiceV1CommentStatus] = pydantic.Field(default=None)
    """
    评论状态
    """

    ip_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ipAddress"),
        pydantic.Field(alias="ipAddress", description="评论者 IP（脱敏存储，如 192.168.1.*）"),
    ] = None
    """
    评论者 IP（脱敏存储，如 192.168.1.*）
    """

    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    评论者地理位置（根据 IP 反查，可能不准确）
    """

    user_agent: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userAgent"),
        pydantic.Field(alias="userAgent", description="User-Agent"),
    ] = None
    """
    User-Agent
    """

    detected_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="detectedLanguage"),
        pydantic.Field(alias="detectedLanguage", description="自动检测的语言代码（ISO 639-1，如 'zh', 'en'）"),
    ] = None
    """
    自动检测的语言代码（ISO 639-1，如 'zh', 'en'）
    """

    is_spam: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSpam"),
        pydantic.Field(alias="isSpam", description="是否标记为垃圾评论"),
    ] = None
    """
    是否标记为垃圾评论
    """

    is_sticky: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSticky"),
        pydantic.Field(alias="isSticky", description="是否置顶评论"),
    ] = None
    """
    是否置顶评论
    """

    parent_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="parentId"), pydantic.Field(alias="parentId", description="父节点ID")
    ] = None
    """
    父节点ID
    """

    children: typing.Optional[typing.List["CommentServiceV1Comment"]] = pydantic.Field(default=None)
    """
    子节点树
    """

    reply_to_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="replyToId"),
        pydantic.Field(alias="replyToId", description="回复的评论ID（记录 '@某人' 关系，可能与 parent_id 不同）"),
    ] = None
    """
    回复的评论ID（记录 '@某人' 关系，可能与 parent_id 不同）
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(alias="createdBy", description="创建者用户ID"),
    ] = None
    """
    创建者用户ID
    """

    updated_by: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="updatedBy"),
        pydantic.Field(alias="updatedBy", description="更新者用户ID"),
    ] = None
    """
    更新者用户ID
    """

    deleted_by: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="deletedBy"),
        pydantic.Field(alias="deletedBy", description="删除者用户ID"),
    ] = None
    """
    删除者用户ID
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="创建时间"),
    ] = None
    """
    创建时间
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="更新时间"),
    ] = None
    """
    更新时间
    """

    deleted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deletedAt"),
        pydantic.Field(alias="deletedAt", description="删除时间"),
    ] = None
    """
    删除时间
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(CommentServiceV1Comment)
