

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .okta_provider_config_provider_config import OktaProviderConfigProviderConfig
from .secret_provider_config_provider_config import SecretProviderConfigProviderConfig
from .secret_with_tolerance_provider_config_provider_config import SecretWithToleranceProviderConfigProviderConfig


class ConnectAuthPluginConfiguration_Github(UniversalBaseModel):
    provider: typing.Literal["github"] = "github"
    provider_config: SecretProviderConfigProviderConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ConnectAuthPluginConfiguration_Slack(UniversalBaseModel):
    provider: typing.Literal["slack"] = "slack"
    provider_config: SecretWithToleranceProviderConfigProviderConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ConnectAuthPluginConfiguration_Stripe(UniversalBaseModel):
    provider: typing.Literal["stripe"] = "stripe"
    provider_config: SecretWithToleranceProviderConfigProviderConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ConnectAuthPluginConfiguration_Gitlab(UniversalBaseModel):
    provider: typing.Literal["gitlab"] = "gitlab"
    provider_config: SecretProviderConfigProviderConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ConnectAuthPluginConfiguration_Zendesk(UniversalBaseModel):
    provider: typing.Literal["zendesk"] = "zendesk"
    provider_config: SecretWithToleranceProviderConfigProviderConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ConnectAuthPluginConfiguration_Openai(UniversalBaseModel):
    provider: typing.Literal["openai"] = "openai"
    provider_config: SecretWithToleranceProviderConfigProviderConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ConnectAuthPluginConfiguration_Okta(UniversalBaseModel):
    provider: typing.Literal["okta"] = "okta"
    provider_config: OktaProviderConfigProviderConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ConnectAuthPluginConfiguration = typing_extensions.Annotated[
    typing.Union[
        ConnectAuthPluginConfiguration_Github,
        ConnectAuthPluginConfiguration_Slack,
        ConnectAuthPluginConfiguration_Stripe,
        ConnectAuthPluginConfiguration_Gitlab,
        ConnectAuthPluginConfiguration_Zendesk,
        ConnectAuthPluginConfiguration_Openai,
        ConnectAuthPluginConfiguration_Okta,
    ],
    pydantic.Field(discriminator="provider"),
]
