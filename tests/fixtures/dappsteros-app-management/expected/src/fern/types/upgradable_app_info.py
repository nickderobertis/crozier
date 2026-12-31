

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .store_app_id import StoreAppId
from .upgradable_app_info_status import UpgradableAppInfoStatus


class UpgradableAppInfo(UniversalBaseModel):
    """
    Schema for `UpgradableAppListOK` response.
    """

    title: str
    version: str = pydantic.Field()
    """
    current version of the installed app
    """

    store_app_id: typing.Optional[StoreAppId] = None
    icon: str
    status: UpgradableAppInfoStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
