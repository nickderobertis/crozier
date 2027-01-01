

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CsrParametersExtensionsSubjectAltName(UniversalBaseModel):
    """
    Subject alternative names extension. See https://www.openssl.org/docs/manmaster/man5/x509v3_config.html#Subject-Alternative-Name
    """

    dns: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Array of DNS names
    """

    ips: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Array of IPs
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
