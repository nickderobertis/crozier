

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .site_service_v1site_status import SiteServiceV1SiteStatus


class SiteServiceV1Site(UniversalBaseModel):
    """
    站点
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    站点ID
    """

    tenant_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="tenantId"), pydantic.Field(alias="tenantId", description="租户ID")
    ] = None
    """
    租户ID
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    站点名称（如'主站'、'博客'）
    """

    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    站点标识（如'main'、'blog'）
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    主域名（如'www.example.com'）
    """

    alternate_domains: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="alternateDomains"),
        pydantic.Field(alias="alternateDomains", description="备用域名列表"),
    ] = None
    """
    备用域名列表
    """

    is_default: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDefault"),
        pydantic.Field(alias="isDefault", description="是否为默认站点"),
    ] = None
    """
    是否为默认站点
    """

    status: typing.Optional[SiteServiceV1SiteStatus] = pydantic.Field(default=None)
    """
    站点状态
    """

    default_locale: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="defaultLocale"),
        pydantic.Field(alias="defaultLocale", description="默认语言（如'zh-CN'、'en-US'）"),
    ] = None
    """
    默认语言（如'zh-CN'、'en-US'）
    """

    template: typing.Optional[str] = pydantic.Field(default=None)
    """
    站点模板（如'blog'、'portfolio'）
    """

    theme: typing.Optional[str] = pydantic.Field(default=None)
    """
    主题名称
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
