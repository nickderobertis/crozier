

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .importable_element import ImportableElement


class MarketConfigDemand(UniversalBaseModel):
    """
    Collection of highly customisable payload objects, properties and constraints to be applied to the demand.
    """

    payloads: typing.Optional[typing.List[ImportableElement]] = pydantic.Field(default=None)
    """
    List of importable payloads to be added to the demand exactly in given order.
            
            Built-in payloads:
              * `golem_workers.payloads.ClusterNodePayload`
            
    """

    properties: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Collection of raw properties to be added to the demand on top of payloads.
    """

    constraints: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of [raw constraints](https://github.com/golemfactory/golem-architecture/pull/83) to be added to the demand on top of payloads.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
