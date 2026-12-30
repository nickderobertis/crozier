

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .abuseiam_constant_restriction_type import AbuseiamConstantRestrictionType


class AbuseiamConstantRestriction(UniversalBaseModel):
    type: typing.Optional[AbuseiamConstantRestrictionType] = pydantic.Field(default=None)
    """
    A constant of type TRUE always applies, and of type FALSE never applies.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
