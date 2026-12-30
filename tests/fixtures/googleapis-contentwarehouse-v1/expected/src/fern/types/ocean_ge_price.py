

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ocean_ge_price_locale import OceanGePriceLocale


class OceanGePrice(UniversalBaseModel):
    """
    GE sale related data
    """

    locale: typing.Optional[typing.List[OceanGePriceLocale]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
