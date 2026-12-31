

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ParameterDestination(UniversalBaseModel):
    """
    Where the parameter value should be placed
    """

    env: typing.Optional[str] = pydantic.Field(default=None)
    """
    The environment variable name for the parameter value
    """

    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path inside the invocation image for the parameter
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
