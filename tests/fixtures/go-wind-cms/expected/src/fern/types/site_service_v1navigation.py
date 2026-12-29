

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .site_service_v1navigation_location import SiteServiceV1NavigationLocation


class SiteServiceV1Navigation(UniversalBaseModel):
    """
    导航
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    导航ID
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    导航名称（如'主导航'、'页脚'）
    """

    location: typing.Optional[SiteServiceV1NavigationLocation] = pydantic.Field(default=None)
    """
    渲染位置
    """

    locale: typing.Optional[str] = pydantic.Field(default=None)
    """
    关联的语言区域（如 'zh-CN', 'en-US'），空值表示默认/通用导航；仅用于后台管理筛选，不影响前端渲染逻辑
    """

    is_active: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isActive"),
        pydantic.Field(alias="isActive", description="是否启用（禁用后前端不渲染）"),
    ] = None
    """
    是否启用（禁用后前端不渲染）
    """

    items: typing.Optional[typing.List["SiteServiceV1NavigationItem"]] = pydantic.Field(default=None)
    """
    导航项列表（按 sort_order 排序）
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


from .site_service_v1navigation_item import SiteServiceV1NavigationItem

update_forward_refs(SiteServiceV1Navigation, SiteServiceV1NavigationItem=SiteServiceV1NavigationItem)
