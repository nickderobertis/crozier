

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .base_endpoint import BaseEndpoint
from .end_point_any_value import EndPointAnyValue


class EndPointAny(BaseEndpoint):
    value: typing.Optional[EndPointAnyValue] = pydantic.Field(default=None)
    """
    It's *either* {url} OR {address and ports}.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
