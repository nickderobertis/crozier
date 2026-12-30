

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ach_failure_return_code import AchFailureReturnCode


class AchFailure(UniversalBaseModel):
    return_code: typing.Optional[AchFailureReturnCode] = pydantic.Field(default=None)
    """
    NACHA return reason code (e.g., R01, R02, R03)
    """

    return_description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable return reason
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
