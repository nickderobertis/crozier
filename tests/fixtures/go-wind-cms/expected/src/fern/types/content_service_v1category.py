

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .content_service_v1category_status import ContentServiceV1CategoryStatus
from .content_service_v1category_translation import ContentServiceV1CategoryTranslation


class ContentServiceV1Category(UniversalBaseModel):
    """
    类别
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    类别ID
    """

    status: typing.Optional[ContentServiceV1CategoryStatus] = pydantic.Field(default=None)
    """
    分类状态
    """

    sort_order: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sortOrder"),
        pydantic.Field(alias="sortOrder", description="排序优先级（数值越小越靠前，同级分类间排序）"),
    ] = None
    """
    排序优先级（数值越小越靠前，同级分类间排序）
    """

    is_nav: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNav"),
        pydantic.Field(alias="isNav", description="是否显示在导航菜单"),
    ] = None
    """
    是否显示在导航菜单
    """

    icon: typing.Optional[str] = pydantic.Field(default=None)
    """
    分类图标
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    唯一代码（如 slug、编码等，便于唯一标识分类）
    """

    thumbnail: typing.Optional[str] = pydantic.Field(default=None)
    """
    缩略图（全语言共用，存主表）
    """

    post_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="postCount"),
        pydantic.Field(alias="postCount", description="该分类下的文章总数（含子分类，可选）"),
    ] = None
    """
    该分类下的文章总数（含子分类，可选）
    """

    direct_post_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="directPostCount"),
        pydantic.Field(alias="directPostCount", description="该分类下的直接文章数（不含子分类）"),
    ] = None
    """
    该分类下的直接文章数（不含子分类）
    """

    translations: typing.Optional[typing.List[ContentServiceV1CategoryTranslation]] = pydantic.Field(default=None)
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

    custom_fields: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="customFields"),
        pydantic.Field(alias="customFields", description="自定义字段，键值对形式，便于扩展"),
    ] = None
    """
    自定义字段，键值对形式，便于扩展
    """

    content_model_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contentModelId"),
        pydantic.Field(
            alias="contentModelId", description="绑定的内容模型ID（该分类下的内容继承模型字段，0/null=无绑定）"
        ),
    ] = None
    """
    绑定的内容模型ID（该分类下的内容继承模型字段，0/null=无绑定）
    """

    parent_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="parentId"), pydantic.Field(alias="parentId", description="父节点ID")
    ] = None
    """
    父节点ID
    """

    children: typing.Optional[typing.List["ContentServiceV1Category"]] = pydantic.Field(default=None)
    """
    子节点树
    """

    depth: typing.Optional[int] = pydantic.Field(default=None)
    """
    分类层级深度（0=顶级，1=二级，以此类推）
    """

    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    物化路径（Materialized Path），如 '1/5/23'，便于层级查询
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


update_forward_refs(ContentServiceV1Category)
