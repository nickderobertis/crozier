

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .country_click_distribution_item import CountryClickDistributionItem


class CountryClickDistribution(UniversalBaseModel):
    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    To store confidence in the distribution in cases when total is not set.
    """

    item: typing.Optional[typing.List[CountryClickDistributionItem]] = None
    total: typing.Optional[float] = pydantic.Field(default=None)
    """
    To store total clicks on this page/domain.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
