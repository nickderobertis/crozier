

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationClientCertificate(UniversalBaseModel):
    enabled: bool
    certificate: typing.Optional[str] = pydantic.Field(default=None)
    """
    The full certificate as a multi-line string. Filesystem paths are not supported.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    The full key as a multi-line string. Filesystem paths are not supported.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
