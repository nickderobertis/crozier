

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .site_service_v1navigation_item_link_type import SiteServiceV1NavigationItemLinkType


class SiteServiceV1NavigationItem(UniversalBaseModel):
    """
    导航项目项
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    导航项目项ID
    """

    navigation_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="navigationId"),
        pydantic.Field(alias="navigationId", description="所属导航项目菜单ID"),
    ] = None
    """
    所属导航项目菜单ID
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    显示文本（单语言，多语言通过多套导航项目实现）
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    描述文本（用于悬停提示或移动端）
    """

    icon: typing.Optional[str] = pydantic.Field(default=None)
    """
    图标（支持 Font Awesome 格式如 'fas fa-home'，或 SVG URL）
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    目标 URL（link_type=CUSTOM/EXTERNAL 时必填；关联类型可自动生成）
    """

    link_type: typing_extensions.Annotated[
        typing.Optional[SiteServiceV1NavigationItemLinkType],
        FieldMetadata(alias="linkType"),
        pydantic.Field(alias="linkType", description="链接类型"),
    ] = None
    """
    链接类型
    """

    object_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="objectId"),
        pydantic.Field(alias="objectId", description="关联对象ID（link_type=POST/PAGE/CATEGORY 时使用）"),
    ] = None
    """
    关联对象ID（link_type=POST/PAGE/CATEGORY 时使用）
    """

    sort_order: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sortOrder"),
        pydantic.Field(alias="sortOrder", description="排序优先级（数值越小越靠前）"),
    ] = None
    """
    排序优先级（数值越小越靠前）
    """

    is_open_new_tab: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOpenNewTab"),
        pydantic.Field(alias="isOpenNewTab", description="是否在新标签页打开"),
    ] = None
    """
    是否在新标签页打开
    """

    is_invalid: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isInvalid"),
        pydantic.Field(
            alias="isInvalid",
            description="是否无效（如关联的文章/页面被删除或设置为不可见，前端可根据此字段决定是否隐藏该导航项目项）",
        ),
    ] = None
    """
    是否无效（如关联的文章/页面被删除或设置为不可见，前端可根据此字段决定是否隐藏该导航项目项）
    """

    required_permission: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="requiredPermission"),
        pydantic.Field(
            alias="requiredPermission",
            description="访问权限标识（如 view_admin_panel，前端可根据用户权限决定是否显示该导航项目项）",
        ),
    ] = None
    """
    访问权限标识（如 view_admin_panel，前端可根据用户权限决定是否显示该导航项目项）
    """

    parent_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="parentId"),
        pydantic.Field(alias="parentId", description="父菜单项ID（0 表示顶级项）"),
    ] = None
    """
    父菜单项ID（0 表示顶级项）
    """

    children: typing.Optional[typing.List["SiteServiceV1NavigationItem"]] = pydantic.Field(default=None)
    """
    子节点树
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


update_forward_refs(SiteServiceV1NavigationItem)
