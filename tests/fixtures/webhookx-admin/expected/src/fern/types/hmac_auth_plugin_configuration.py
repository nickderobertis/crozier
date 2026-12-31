

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .hmac_auth_plugin_configuration_encoding import HmacAuthPluginConfigurationEncoding
from .hmac_auth_plugin_configuration_hash import HmacAuthPluginConfigurationHash


class HmacAuthPluginConfiguration(UniversalBaseModel):
    """
    The hmac-auth plugin configuration
    """

    hash: HmacAuthPluginConfigurationHash = pydantic.Field()
    """
    The hash algorithm used to generate the HMAC signature.
    """

    encoding: HmacAuthPluginConfigurationEncoding = pydantic.Field()
    """
    The encoding format of the generated signature.
    """

    signature_header: str = pydantic.Field()
    """
    The HTTP header name where the HMAC signature is sent.
    """

    secret: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
