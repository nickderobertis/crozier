

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .content_service_v1page_editor_type import ContentServiceV1PageEditorType
from .content_service_v1page_status import ContentServiceV1PageStatus
from .content_service_v1page_translation import ContentServiceV1PageTranslation
from .content_service_v1page_type import ContentServiceV1PageType
from .content_service_v1section import ContentServiceV1Section


class ContentServiceV1Page(UniversalBaseModel):
    """
    页面
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    页面ID
    """

    status: typing.Optional[ContentServiceV1PageStatus] = pydantic.Field(default=None)
    """
    页面状态
    """

    type: typing.Optional[ContentServiceV1PageType] = pydantic.Field(default=None)
    """
    页面类型（首页/404/普通页面等，影响路由和渲染逻辑）
    """

    editor_type: typing_extensions.Annotated[
        typing.Optional[ContentServiceV1PageEditorType],
        FieldMetadata(alias="editorType"),
        pydantic.Field(alias="editorType", description="编辑器类型"),
    ] = None
    """
    编辑器类型
    """

    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    页面唯一标识（默认语言，URL 友好，决定主路由）
    """

    author_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="authorId"),
        pydantic.Field(alias="authorId", description="页面作者ID"),
    ] = None
    """
    页面作者ID
    """

    author_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="authorName"),
        pydantic.Field(alias="authorName", description="页面作者名称"),
    ] = None
    """
    页面作者名称
    """

    disallow_comment: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disallowComment"),
        pydantic.Field(alias="disallowComment", description="是否禁止评论（默认 true，页面通常关闭评论）"),
    ] = None
    """
    是否禁止评论（默认 true，页面通常关闭评论）
    """

    redirect_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="redirectUrl"),
        pydantic.Field(alias="redirectUrl", description="重定向 URL"),
    ] = None
    """
    重定向 URL
    """

    show_in_navigation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showInNavigation"),
        pydantic.Field(alias="showInNavigation", description="是否在主导航中显示（用于自动生成菜单）"),
    ] = None
    """
    是否在主导航中显示（用于自动生成菜单）
    """

    sort_order: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sortOrder"),
        pydantic.Field(alias="sortOrder", description="导航排序（数值越小越靠前）"),
    ] = None
    """
    导航排序（数值越小越靠前）
    """

    template: typing.Optional[str] = pydantic.Field(default=None)
    """
    页面模板名称（如 'about-us', 'contact'，覆盖全局默认模板）
    """

    is_custom_template: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCustomTemplate"),
        pydantic.Field(alias="isCustomTemplate", description="是否使用自定义模板代码（而非预设模板）"),
    ] = None
    """
    是否使用自定义模板代码（而非预设模板）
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

    content_model_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contentModelId"),
        pydantic.Field(alias="contentModelId", description="绑定的内容模型ID（该页面继承模型字段，0/null=无绑定）"),
    ] = None
    """
    绑定的内容模型ID（该页面继承模型字段，0/null=无绑定）
    """

    translations: typing.Optional[typing.List[ContentServiceV1PageTranslation]] = pydantic.Field(default=None)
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

    sections: typing.Optional[typing.List[ContentServiceV1Section]] = pydantic.Field(default=None)
    """
    页面区块列表（嵌套子部件，随页面整体读写）
    """

    parent_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="parentId"),
        pydantic.Field(alias="parentId", description="父页面ID（0 表示顶级页面，用于构建站点树形结构）"),
    ] = None
    """
    父页面ID（0 表示顶级页面，用于构建站点树形结构）
    """

    children: typing.Optional[typing.List["ContentServiceV1Page"]] = pydantic.Field(default=None)
    """
    子节点树
    """

    depth: typing.Optional[int] = pydantic.Field(default=None)
    """
    页面层级深度（0=顶级，1=二级，用于面包屑导航）
    """

    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    物化路径（如 '1/5/23'，便于层级查询）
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


update_forward_refs(ContentServiceV1Page)
