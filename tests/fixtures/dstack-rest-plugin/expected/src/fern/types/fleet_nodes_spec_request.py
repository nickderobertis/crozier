

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FleetNodesSpecRequest(UniversalBaseModel):
    min: int = pydantic.Field()
    """
    The minimum number of instances to maintain in the fleet
    """

    target: int = pydantic.Field()
    """
    The number of instances to provision on fleet apply. `min` <= `target` <= `max` Defaults to `min`
    """

    max: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of instances allowed in the fleet. Unlimited if not specified
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
