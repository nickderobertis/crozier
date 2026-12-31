

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .certificate_response_certificate_chain_item import CertificateResponseCertificateChainItem
from .certificate_response_data import CertificateResponseData


class CertificateResponse(UniversalBaseModel):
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

    is_ca: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if this is a CA
    """

    valid_from: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Validity start date
    """

    valid_to: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Validity end date
    """

    serial_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Certificate serial number
    """

    ca_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the signing CA
    """

    certificate_chain: typing.Optional[typing.List[CertificateResponseCertificateChainItem]] = None
    days_remaining: typing.Optional[int] = pydantic.Field(default=None)
    """
    Days until expiration
    """

    is_expired: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if certificate is expired
    """

    data: typing.Optional[CertificateResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
