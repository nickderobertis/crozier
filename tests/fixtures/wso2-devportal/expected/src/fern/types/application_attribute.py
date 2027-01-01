

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApplicationAttribute(UniversalBaseModel):
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    description of the application attribute
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    type of the input element to display
    """

    tooltip: typing.Optional[str] = pydantic.Field(default=None)
    """
    tooltop to display for the input element
    """

    required: typing.Optional[str] = pydantic.Field(default=None)
    """
    whether this is a required attribute
    """

    attribute: typing.Optional[str] = pydantic.Field(default=None)
    """
    the name of the attribute
    """

    hidden: typing.Optional[str] = pydantic.Field(default=None)
    """
    whether this is a hidden attribute
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
