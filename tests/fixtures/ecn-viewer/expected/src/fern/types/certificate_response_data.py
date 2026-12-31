

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CertificateResponseData(UniversalBaseModel):
    certificate: typing.Optional[str] = pydantic.Field(default=None)
    """
    PEM encoded certificate
    """

    private_key: typing.Optional[str] = pydantic.Field(default=None)
    """
    PEM encoded private key
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
