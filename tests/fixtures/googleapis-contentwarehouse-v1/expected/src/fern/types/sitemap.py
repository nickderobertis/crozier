

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_sitemap_subresult_list import QualitySitemapSubresultList
from .quality_sitemap_target_group import QualitySitemapTargetGroup
from .sdr_page_anchors_doc_info import SdrPageAnchorsDocInfo
from .sitemap_deprecated_target import SitemapDeprecatedTarget
from .sitemap_sitemap_type import SitemapSitemapType


class Sitemap(UniversalBaseModel):
    """
    Note: If you are going to populate any new field in this proto, you probably need to go through the go/dj-new-field and go/index-changes process.
    """

    deprecated_source_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DEPRECATEDSourceTitle"),
        pydantic.Field(
            alias="DEPRECATEDSourceTitle",
            description="DEPRECATED DEPRECATED DEPRECATED In case you didn't realize, these fields are (and have been for some time) deprecated. We'll stop pushing their data to production soon (probably Feb/09) and after a few weeks we'll probably remove them.",
        ),
    ] = None
    """
    DEPRECATED DEPRECATED DEPRECATED In case you didn't realize, these fields are (and have been for some time) deprecated. We'll stop pushing their data to production soon (probably Feb/09) and after a few weeks we'll probably remove them.
    """

    target_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[QualitySitemapTargetGroup]],
        FieldMetadata(alias="TargetGroups"),
        pydantic.Field(
            alias="TargetGroups",
            description="One Sitemap can contain multiple TargetGroups, but only one of them will be displayed to the user - this decision will be made at displaying time and can take into account various factors, such as the users' language and country, currently running experiments, etc.",
        ),
    ] = None
    """
    One Sitemap can contain multiple TargetGroups, but only one of them will be displayed to the user - this decision will be made at displaying time and can take into account various factors, such as the users' language and country, currently running experiments, etc.
    """

    deprecated_target: typing_extensions.Annotated[
        typing.Optional[typing.List[SitemapDeprecatedTarget]],
        FieldMetadata(alias="deprecatedTarget"),
        pydantic.Field(alias="deprecatedTarget"),
    ] = None
    page_anchors_doc_info: typing_extensions.Annotated[
        typing.Optional[SdrPageAnchorsDocInfo],
        FieldMetadata(alias="pageAnchorsDocInfo"),
        pydantic.Field(
            alias="pageAnchorsDocInfo",
            description="This field is populated in the Sitemap MDU subpopulator from cdoc data. This is used to store page anchors information for TopicTagsScrolltoFlow.",
        ),
    ] = None
    """
    This field is populated in the Sitemap MDU subpopulator from cdoc data. This is used to store page anchors information for TopicTagsScrolltoFlow.
    """

    search_in_site: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="searchInSite"),
        pydantic.Field(alias="searchInSite", description="Enable site search."),
    ] = None
    """
    Enable site search.
    """

    sitemap_type: typing_extensions.Annotated[
        typing.Optional[SitemapSitemapType], FieldMetadata(alias="sitemapType"), pydantic.Field(alias="sitemapType")
    ] = None
    source_orgfp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceOrgfp"),
        pydantic.Field(alias="sourceOrgfp", description="prevents cross-domain forwarding"),
    ] = None
    """
    prevents cross-domain forwarding
    """

    source_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceUrl"), pydantic.Field(alias="sourceUrl")
    ] = None
    subresult_list: typing_extensions.Annotated[
        typing.Optional[QualitySitemapSubresultList],
        FieldMetadata(alias="subresultList"),
        pydantic.Field(
            alias="subresultList",
            description="This field is populated in the Sitemap MDU subpopulator from cdoc data. It's not set in the cdoc Sitemap.",
        ),
    ] = None
    """
    This field is populated in the Sitemap MDU subpopulator from cdoc data. It's not set in the cdoc Sitemap.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
