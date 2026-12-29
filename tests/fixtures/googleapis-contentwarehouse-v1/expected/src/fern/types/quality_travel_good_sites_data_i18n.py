

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_travel_good_sites_data_i18n_type import QualityTravelGoodSitesDataI18NType


class QualityTravelGoodSitesDataI18N(UniversalBaseModel):
    locale: typing.Optional[str] = None
    type: typing.Optional[QualityTravelGoodSitesDataI18NType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
