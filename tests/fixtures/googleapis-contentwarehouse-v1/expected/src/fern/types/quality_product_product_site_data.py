

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_product_product_site_data_locale_data import QualityProductProductSiteDataLocaleData


class QualityProductProductSiteData(UniversalBaseModel):
    """
    Protocol message for data related to product sites. This data is stored as signals data in docjoins.
    """

    locale: typing.Optional[typing.List[QualityProductProductSiteDataLocaleData]] = pydantic.Field(default=None)
    """
    Data for each locale.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
