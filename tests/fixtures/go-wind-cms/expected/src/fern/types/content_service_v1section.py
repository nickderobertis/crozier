

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_service_v1section_translation import ContentServiceV1SectionTranslation
from .content_service_v1section_type import ContentServiceV1SectionType


class ContentServiceV1Section(UniversalBaseModel):
    """
    页面区块（语言无关的结构，内容随语言变化在翻译表中）。
     作为 Page 的嵌套子部件随页面整体读写，无独立服务入口。
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    区块ID
    """

    page_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pageId"), pydantic.Field(alias="pageId", description="所属页面ID")
    ] = None
    """
    所属页面ID
    """

    type: typing.Optional[ContentServiceV1SectionType] = pydantic.Field(default=None)
    """
    区块类型
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    区块名称（后台标识用，语言无关）
    """

    sort_order: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sortOrder"),
        pydantic.Field(alias="sortOrder", description="排序（越小越靠前）"),
    ] = None
    """
    排序（越小越靠前）
    """

    config: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    区块样式/布局配置（边距、CSS class、列数等，语言无关）
    """

    translations: typing.Optional[typing.List[ContentServiceV1SectionTranslation]] = pydantic.Field(default=None)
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
