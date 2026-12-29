

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .secrets_engine_config_response_data_config import SecretsEngineConfigResponseDataConfig


class SecretsEngineConfigResponseData(UniversalBaseModel):
    config: typing.Optional[SecretsEngineConfigResponseDataConfig] = None
    accessor: typing.Optional[str] = None
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    User-friendly description for this mount.
    """

    external_entropy_access: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to give the mount access to Vault's external entropy.
    """

    local: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Mark the mount as a local mount, which is not replicated and is unaffected by replication.
    """

    options: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The options to pass into the backend. Should be a json object with string keys and values.
    """

    plugin_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    The semantic version of the plugin to use, or image tag if `oci_image` is provided.
    """

    running_plugin_version: typing.Optional[str] = None
    seal_wrap: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to turn on seal wrapping for the mount.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of the backend. Example: "passthrough"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
