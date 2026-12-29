

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .domain_services import DomainServices
from .domain_status import DomainStatus


class Domain(UniversalBaseModel):
    id: typing.Optional[int] = None
    domain: typing.Optional[str] = None
    expiry_date: typing.Optional[dt.date] = None
    registered_date: typing.Optional[dt.date] = None
    renew: typing.Optional[bool] = None
    registrant: typing.Optional[str] = None
    status: typing.Optional[DomainStatus] = pydantic.Field(default=None)
    """
    Domain status
    """

    nameservers: typing.Optional[typing.List[str]] = None
    services: typing.Optional[DomainServices] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
