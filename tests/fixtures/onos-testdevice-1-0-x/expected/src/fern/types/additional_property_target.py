

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AdditionalPropertyTarget(UniversalBaseModel):
    """
    Optionally specify a target other than the default (only on PATCH method)
    """

    target: typing.Optional[str] = pydantic.Field(default=None)
    """
    an override of the target (target)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
