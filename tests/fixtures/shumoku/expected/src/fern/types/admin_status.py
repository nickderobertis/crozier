

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .admin_status_database import AdminStatusDatabase
from .admin_status_plugins import AdminStatusPlugins
from .admin_status_realtime import AdminStatusRealtime
from .admin_status_schedulers import AdminStatusSchedulers
from .admin_status_status import AdminStatusStatus
from .admin_status_topologies import AdminStatusTopologies


class AdminStatus(UniversalBaseModel):
    status: AdminStatusStatus
    timestamp: int
    uptime_seconds: typing_extensions.Annotated[
        float, FieldMetadata(alias="uptimeSeconds"), pydantic.Field(alias="uptimeSeconds")
    ]
    database: AdminStatusDatabase
    topologies: AdminStatusTopologies
    plugins: AdminStatusPlugins
    realtime: AdminStatusRealtime
    schedulers: AdminStatusSchedulers

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
