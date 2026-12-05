

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RcsSnapshot(UniversalBaseModel):
    index: int
    active: bool
    propellant_available: bool
    control_map: str = pydantic.Field()
    """
    Active control-axis flags (e.g. "Pitch|Yaw").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
