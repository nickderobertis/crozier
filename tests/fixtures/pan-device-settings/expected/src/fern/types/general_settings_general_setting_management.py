

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GeneralSettingsGeneralSettingManagement(UniversalBaseModel):
    auto_acquire_commit_lock: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Automatically acquire commit lock
    """

    enable_certificate_expiration_check: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Certificate expiration check
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
