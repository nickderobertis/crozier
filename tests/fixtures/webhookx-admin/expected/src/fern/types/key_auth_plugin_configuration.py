

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .key_auth_plugin_configuration_param_locations_item import KeyAuthPluginConfigurationParamLocationsItem


class KeyAuthPluginConfiguration(UniversalBaseModel):
    """
    The key-auth plugin configuration
    """

    param_name: str = pydantic.Field()
    """
    The parameter name of api key.
    """

    param_locations: typing.List[KeyAuthPluginConfigurationParamLocationsItem] = pydantic.Field()
    """
    The locations where the api key can be provided.
    """

    key: str = pydantic.Field()
    """
    The api key used for authentication
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
