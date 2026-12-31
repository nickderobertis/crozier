

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_default_resource_resource import ResponseDefaultResourceResource


class ResponseDefaultResource(UniversalBaseModel):
    resource: typing.Optional[ResponseDefaultResourceResource] = None
    status: typing.Optional[int] = pydantic.Field(default=None)
    """
    Status code
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
