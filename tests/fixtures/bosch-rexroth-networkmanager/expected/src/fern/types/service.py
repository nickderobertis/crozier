

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_name import ServiceName


class Service(UniversalBaseModel):
    """
    The state of the service
    """

    name: typing.Optional[ServiceName] = pydantic.Field(default=None)
    """
    The name of the service
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Service is enabled
    """

    active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Service is active
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
