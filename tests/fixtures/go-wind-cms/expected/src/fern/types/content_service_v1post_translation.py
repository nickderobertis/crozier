

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_service_v1seo_meta import ContentServiceV1SeoMeta


class ContentServiceV1PostTranslation(UniversalBaseModel):
    """
    帖子翻译
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    帖子翻译ID
    """

    post_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="postId"), pydantic.Field(alias="postId", description="关联的帖子ID")
    ] = None
    """
    关联的帖子ID
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(alias="languageCode", description="语言代码"),
    ] = None
    """
    语言代码
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    帖子标题
    """

    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    语言特定 slug（覆盖主表 slug，如中文用拼音 /post/hou-duan）
    """

    summary: typing.Optional[str] = pydantic.Field(default=None)
    """
    帖子摘要
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    帖子内容
    """

    original_content: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalContent"),
        pydantic.Field(alias="originalContent", description="原始内容"),
    ] = None
    """
    原始内容
    """

    full_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fullPath"),
        pydantic.Field(alias="fullPath", description="完整路径（如 /zh-CN/blog/post-slug）"),
    ] = None
    """
    完整路径（如 /zh-CN/blog/post-slug）
    """

    word_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="wordCount"),
        pydantic.Field(alias="wordCount", description="当前语言版本的字数（中文按字符数，英文按单词数）"),
    ] = None
    """
    当前语言版本的字数（中文按字符数，英文按单词数）
    """

    seo: typing.Optional[ContentServiceV1SeoMeta] = None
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
