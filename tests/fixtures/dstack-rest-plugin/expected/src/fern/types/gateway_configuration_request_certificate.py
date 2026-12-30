

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GatewayConfigurationRequestCertificate_LetsEncrypt(UniversalBaseModel):
    """
    The SSL certificate configuration. Set to `null` to disable. Defaults to `type: lets-encrypt`
    """

    type: typing.Literal["lets-encrypt"] = "lets-encrypt"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GatewayConfigurationRequestCertificate_Acm(UniversalBaseModel):
    """
    The SSL certificate configuration. Set to `null` to disable. Defaults to `type: lets-encrypt`
    """

    type: typing.Literal["acm"] = "acm"
    arn: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


GatewayConfigurationRequestCertificate = typing_extensions.Annotated[
    typing.Union[GatewayConfigurationRequestCertificate_LetsEncrypt, GatewayConfigurationRequestCertificate_Acm],
    pydantic.Field(discriminator="type"),
]
