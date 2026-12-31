

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CertificateRenewResponse(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the certificate
    """

    subject: typing.Optional[str] = pydantic.Field(default=None)
    """
    Subject of the certificate
    """

    hosts: typing.Optional[str] = pydantic.Field(default=None)
    """
    Comma-separated list of hosts
    """

    valid_from: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    New validity start date
    """

    valid_to: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    New validity end date
    """

    renewed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if certificate was successfully renewed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
