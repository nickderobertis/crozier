

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AutomationStatusErrorsItem(UniversalBaseModel):
    """
    Automation Status Errors
    """

    code: typing.Optional[float] = pydantic.Field(default=None)
    """
    An error code similar to http status codes
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human readable description of the error
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the error
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
