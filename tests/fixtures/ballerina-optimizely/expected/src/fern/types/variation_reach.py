

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VariationReach(UniversalBaseModel):
    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of visitors exposed to this particular variation
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the variation
    """

    variation_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for the variation
    """

    variation_reach: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
