

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ContentCloudSettingsHawkeyePaeDiscovery(UniversalBaseModel):
    interval: typing.Optional[int] = None
    retry_times: typing.Optional[int] = None
    use_fixed_pae_fqdn: typing.Optional[bool] = None
    use_fixed_chs_fqdn: typing.Optional[bool] = None
    multi_fqdn_support: typing.Optional[bool] = None
    discovery_address: typing.Optional[str] = None
    pae_address: typing.Optional[str] = None
    chs_address: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
