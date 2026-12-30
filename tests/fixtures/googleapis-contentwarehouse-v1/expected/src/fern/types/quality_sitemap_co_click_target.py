

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_sitemap_co_click_target_doc import QualitySitemapCoClickTargetDoc


class QualitySitemapCoClickTarget(UniversalBaseModel):
    docs: typing.Optional[typing.List[QualitySitemapCoClickTargetDoc]] = None
    language: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
