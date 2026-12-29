

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ContentServiceV1SeoMeta(UniversalBaseModel):
    """
    SEO 元信息结构设计
    """

    seo_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="seoTitle"),
        pydantic.Field(alias="seoTitle", description="SEO 标题（覆盖页面默认标题）"),
    ] = None
    """
    SEO 标题（覆盖页面默认标题）
    """

    meta_keywords: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="metaKeywords"),
        pydantic.Field(alias="metaKeywords", description="SEO 关键词"),
    ] = None
    """
    SEO 关键词
    """

    meta_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="metaDescription"),
        pydantic.Field(alias="metaDescription", description="SEO 描述"),
    ] = None
    """
    SEO 描述
    """

    og_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ogTitle"),
        pydantic.Field(alias="ogTitle", description="OG 标题（覆盖页面默认标题）"),
    ] = None
    """
    OG 标题（覆盖页面默认标题）
    """

    og_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ogDescription"),
        pydantic.Field(alias="ogDescription", description="OG 描述"),
    ] = None
    """
    OG 描述
    """

    og_image: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ogImage"), pydantic.Field(alias="ogImage", description="OG 图片 URL")
    ] = None
    """
    OG 图片 URL
    """

    canonical_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalUrl"),
        pydantic.Field(
            alias="canonicalUrl",
            description="规范 URL（SEO 用，格式：/{locale}/tag/{slug}，如 /zh-CN/tag/golang，允许自定义以覆盖默认生成的 URL）",
        ),
    ] = None
    """
    规范 URL（SEO 用，格式：/{locale}/tag/{slug}，如 /zh-CN/tag/golang，允许自定义以覆盖默认生成的 URL）
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
