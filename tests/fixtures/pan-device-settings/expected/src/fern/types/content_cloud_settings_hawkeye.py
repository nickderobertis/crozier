

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .content_cloud_settings_hawkeye_conn_pool_settings import ContentCloudSettingsHawkeyeConnPoolSettings
from .content_cloud_settings_hawkeye_pae_discovery import ContentCloudSettingsHawkeyePaeDiscovery


class ContentCloudSettingsHawkeye(UniversalBaseModel):
    public_cloud_server: typing.Optional[str] = None
    conn_pool_settings: typing.Optional[ContentCloudSettingsHawkeyeConnPoolSettings] = None
    pae_discovery: typing.Optional[ContentCloudSettingsHawkeyePaeDiscovery] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
