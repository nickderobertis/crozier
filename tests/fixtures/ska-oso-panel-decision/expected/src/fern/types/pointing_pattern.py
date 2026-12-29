

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pointing_kind import PointingKind
from .pointing_pattern_parameters_item import PointingPatternParametersItem


class PointingPattern(UniversalBaseModel):
    """
    PointingPattern holds the user-configured pointing patterns and current active
    pattern for receptor pointing patterns associated with a target.

    One of each pointing pattern type can be held in the parameters list. Only the
    active pattern will be used for observing; the remainder provide an easy way to
    recover previously edited observing parameters for the target.
    """

    active: typing.Optional[PointingKind] = None
    parameters: typing.Optional[typing.List[PointingPatternParametersItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
