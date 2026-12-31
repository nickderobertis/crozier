

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .remote_function_config import RemoteFunctionConfig


class Http(RemoteFunctionConfig):
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL of the endpoint to POST events to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
