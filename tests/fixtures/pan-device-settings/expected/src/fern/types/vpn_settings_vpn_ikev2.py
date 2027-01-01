

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VpnSettingsVpnIkev2(UniversalBaseModel):
    cookie_threshold: typing.Optional[int] = pydantic.Field(default=None)
    """
    Cookie activation threshold
    """

    max_half_opened_sa: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum half-opened SA
    """

    certificate_cache_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum cached certificates
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
