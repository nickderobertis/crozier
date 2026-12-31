

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .admin_status_schedulers_discovery import AdminStatusSchedulersDiscovery
from .admin_status_schedulers_metrics import AdminStatusSchedulersMetrics


class AdminStatusSchedulers(UniversalBaseModel):
    metrics: AdminStatusSchedulersMetrics
    discovery: AdminStatusSchedulersDiscovery

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
