

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .importable_element import ImportableElement
from .market_config_demand import MarketConfigDemand


class MarketConfig(UniversalBaseModel):
    """
    Definition of the way how prepare the demand and how to process found Proposals.
    """

    demand: typing.Optional[MarketConfigDemand] = None
    filters: typing.Optional[typing.List[ImportableElement]] = pydantic.Field(default=None)
    """
    List of importable filters to be applied on each found proposal.
    """

    sorters: typing.Optional[typing.List[ImportableElement]] = pydantic.Field(default=None)
    """
    List of importable sorters to be applied on all found proposals.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
