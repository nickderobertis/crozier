

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_service_v1post_editor_type import ContentServiceV1PostEditorType
from .content_service_v1post_status import ContentServiceV1PostStatus
from .content_service_v1post_translation import ContentServiceV1PostTranslation


class ContentServiceV1Post(UniversalBaseModel):
    """
    帖子
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    帖子ID
    """

    status: typing.Optional[ContentServiceV1PostStatus] = pydantic.Field(default=None)
    """
    帖子状态
    """

    editor_type: typing_extensions.Annotated[
        typing.Optional[ContentServiceV1PostEditorType],
        FieldMetadata(alias="editorType"),
        pydantic.Field(alias="editorType", description="编辑器类型"),
    ] = None
    """
    编辑器类型
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    唯一编码（必须唯一，建议使用英文）
    """

    disallow_comment: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disallowComment"),
        pydantic.Field(alias="disallowComment", description="帖子是否禁止评论"),
    ] = None
    """
    帖子是否禁止评论
    """

    in_progress: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inProgress"),
        pydantic.Field(alias="inProgress", description="帖子是否正在编辑中（如正在编辑则不允许发布，避免内容不完整）"),
    ] = None
    """
    帖子是否正在编辑中（如正在编辑则不允许发布，避免内容不完整）
    """

    auto_summary: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="autoSummary"),
        pydantic.Field(alias="autoSummary", description="是否自动生成摘要"),
    ] = None
    """
    是否自动生成摘要
    """

    is_featured: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFeatured"),
        pydantic.Field(alias="isFeatured", description="是否推荐"),
    ] = None
    """
    是否推荐
    """

    sort_order: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sortOrder"),
        pydantic.Field(alias="sortOrder", description="排序优先级（数值越小越靠前，同组内排序）"),
    ] = None
    """
    排序优先级（数值越小越靠前，同组内排序）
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
        pydantic.Field(alias="authorName", description="帖子作者名称（游客填写）"),
    ] = None
    """
    帖子作者名称（游客填写）
    """

    thumbnail: typing.Optional[str] = pydantic.Field(default=None)
    """
    缩略图（全语言共用，存主表）
    """

    custom_fields: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="customFields"),
        pydantic.Field(alias="customFields", description="自定义字段，键值对形式，便于扩展"),
    ] = None
    """
    自定义字段，键值对形式，便于扩展
    """

    translations: typing.Optional[typing.List[ContentServiceV1PostTranslation]] = pydantic.Field(default=None)
    """
    多语言翻译列表
    """

    available_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="availableLanguages"),
        pydantic.Field(alias="availableLanguages", description="可用的语言代码列表（快速查询，避免遍历 translations）"),
    ] = None
    """
    可用的语言代码列表（快速查询，避免遍历 translations）
    """

    category_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="categoryIds"),
        pydantic.Field(alias="categoryIds", description="关联的分类ID列表（多选）"),
    ] = None
    """
    关联的分类ID列表（多选）
    """

    tag_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="tagIds"),
        pydantic.Field(alias="tagIds", description="关联的标签ID列表（多选）"),
    ] = None
    """
    关联的标签ID列表（多选）
    """

    password_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="passwordHash"),
        pydantic.Field(alias="passwordHash", description="密码哈希"),
    ] = None
    """
    密码哈希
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

    publish_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="publishTime"),
        pydantic.Field(alias="publishTime", description="发布时间"),
    ] = None
    """
    发布时间
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
