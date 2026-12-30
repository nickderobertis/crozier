

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_sitemap_breadcrumb_target_doc import QualitySitemapBreadcrumbTargetDoc


class QualitySitemapBreadcrumbTarget(UniversalBaseModel):
    """
    Sitelink candidates that is generated from breadcrumbs.
    """

    docs: typing.Optional[typing.List[QualitySitemapBreadcrumbTargetDoc]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
