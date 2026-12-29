

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .domain_services_webhotel import DomainServicesWebhotel


class DomainServices(UniversalBaseModel):
    """
    Domain services
    """

    registrar: typing.Optional[bool] = None
    dns: typing.Optional[bool] = None
    email: typing.Optional[bool] = None
    webhotel: typing.Optional[DomainServicesWebhotel] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
