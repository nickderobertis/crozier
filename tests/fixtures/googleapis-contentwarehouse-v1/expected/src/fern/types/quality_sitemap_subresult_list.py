

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_sitemap_subresult import QualitySitemapSubresult


class QualitySitemapSubresultList(UniversalBaseModel):
    """
    A container for encapsulating a list of sub-results.
    """

    subresult: typing.Optional[typing.List[QualitySitemapSubresult]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
