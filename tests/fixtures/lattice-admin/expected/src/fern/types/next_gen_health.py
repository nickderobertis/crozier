

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .next_gen_health_components_value import NextGenHealthComponentsValue


class NextGenHealth(UniversalBaseModel):
    healthy: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Overall health status of all next-gen components
    """

    components: typing.Optional[typing.Dict[str, NextGenHealthComponentsValue]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
