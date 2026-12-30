

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_service_v1seo_meta import ContentServiceV1SeoMeta


class ContentServiceV1PageTranslation(UniversalBaseModel):
    """
    页面翻译
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    翻译记录ID
    """

    page_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pageId"), pydantic.Field(alias="pageId", description="关联的页面ID")
    ] = None
    """
    关联的页面ID
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(alias="languageCode", description="语言代码（ISO 639-1 标准）"),
    ] = None
    """
    语言代码（ISO 639-1 标准）
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    页面标题
    """

    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    语言特定的 slug（覆盖主表 slug，用于多语言路由，如中文用拼音）
    """

    cover_image: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="coverImage"),
        pydantic.Field(alias="coverImage", description="封面图"),
    ] = None
    """
    封面图
    """

    full_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fullPath"),
        pydantic.Field(alias="fullPath", description="完整路径（如 /zh-CN/about-us），首页应为 '/' 或 '/zh-CN/'"),
    ] = None
    """
    完整路径（如 /zh-CN/about-us），首页应为 '/' 或 '/zh-CN/'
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
