

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_service_v1tag_status import ContentServiceV1TagStatus
from .content_service_v1tag_translation import ContentServiceV1TagTranslation


class ContentServiceV1Tag(UniversalBaseModel):
    """
    标签
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    标签ID
    """

    status: typing.Optional[ContentServiceV1TagStatus] = pydantic.Field(default=None)
    """
    标签状态
    """

    color: typing.Optional[str] = pydantic.Field(default=None)
    """
    标签颜色（HEX 格式，如 '#3498db'，用于标签云/前端展示）
    """

    icon: typing.Optional[str] = pydantic.Field(default=None)
    """
    标签图标（可选，支持图标名称如 'fas fa-code' 或 SVG URL）
    """

    group: typing.Optional[str] = pydantic.Field(default=None)
    """
    标签分组（可选，如 '技术栈'、'行业'，用于后台分类管理，不影响前台展示）
    """

    sort_order: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sortOrder"),
        pydantic.Field(alias="sortOrder", description="排序优先级（数值越小越靠前，同组内排序）"),
    ] = None
    """
    排序优先级（数值越小越靠前，同组内排序）
    """

    is_featured: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFeatured"),
        pydantic.Field(alias="isFeatured", description="是否推荐"),
    ] = None
    """
    是否推荐
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    唯一代码（如 slug、编码等，便于唯一标识标签）
    """

    post_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="postCount"),
        pydantic.Field(
            alias="postCount", description="使用该标签的文章总数（跨所有语言，仅统计 status=ACTIVE 的文章）"
        ),
    ] = None
    """
    使用该标签的文章总数（跨所有语言，仅统计 status=ACTIVE 的文章）
    """

    translations: typing.Optional[typing.List[ContentServiceV1TagTranslation]] = pydantic.Field(default=None)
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
