

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .crawler_changerate_single_component_distribution import CrawlerChangerateSingleComponentDistribution


class CrawlerChangerateMultipleComponentDistribution(UniversalBaseModel):
    """
    Proto contains parameters for a multiple component distributions, where each component has non-negative weight and the sum of component weights is 1.
    """

    components: typing.Optional[typing.List[CrawlerChangerateSingleComponentDistribution]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
