

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AdditionalPropertiesUnchTarget(UniversalBaseModel):
    """
    both the additional property 'unchanged' and the 'target'
    """

    target: typing.Optional[str] = pydantic.Field(default=None)
    """
    an override of the target (target)
    """

    unchanged: typing.Optional[str] = pydantic.Field(default=None)
    """
    A comma seperated list of unchanged mandatory attribute names
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
