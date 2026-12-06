

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GridpointHazardsValuesItemValueItem(UniversalBaseModel):
    """
    A value object representing an expected hazard.
    """

    phenomenon: str = pydantic.Field()
    """
    Hazard code. This value will correspond to a P-VTEC phenomenon code as defined in NWS Directive 10-1703.
    """

    significance: str = pydantic.Field()
    """
    Significance code. This value will correspond to a P-VTEC significance code as defined in NWS Directive 10-1703. This will most frequently be "A" for a watch or "Y" for an advisory.
    """

    event_number: typing.Optional[int] = pydantic.Field(default=None)
    """
    Event number. If this hazard refers to a national or regional center product (such as a Storm Prediction Center convective watch), this value will be the sequence number of that product.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
