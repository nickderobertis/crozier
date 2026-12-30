

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .abuseiam_special_restriction_type import AbuseiamSpecialRestrictionType


class AbuseiamSpecialRestriction(UniversalBaseModel):
    """
    A SpecialRestriction is a standardized UserRestriction which lives in a table maintained via CDD.
    """

    type: typing.Optional[AbuseiamSpecialRestrictionType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
