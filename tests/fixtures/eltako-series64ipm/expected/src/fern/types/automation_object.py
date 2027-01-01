

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .configuration import Configuration


class AutomationObject(UniversalBaseModel):
    """
    Automation configuration
    """

    configuration: typing.Optional[Configuration] = None
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable explanation of automation.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Flag that indicates whether the rule should be evaluated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
