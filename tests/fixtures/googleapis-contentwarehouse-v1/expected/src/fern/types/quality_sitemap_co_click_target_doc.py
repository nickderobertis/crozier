

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_sitemap_co_click_target_doc_co_click_by_locale import QualitySitemapCoClickTargetDocCoClickByLocale


class QualitySitemapCoClickTargetDoc(UniversalBaseModel):
    co_click_by_locale: typing_extensions.Annotated[
        typing.Optional[typing.List[QualitySitemapCoClickTargetDocCoClickByLocale]],
        FieldMetadata(alias="coClickByLocale"),
        pydantic.Field(alias="coClickByLocale"),
    ] = None
    title: typing.Optional[str] = None
    url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
