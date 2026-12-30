

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .task_catalog_access_request_status import TaskCatalogAccessRequestStatus


class TaskCatalogAccess(UniversalBaseModel):
    restricted: bool
    granted: typing.Optional[bool] = None
    request_status: typing.Optional[TaskCatalogAccessRequestStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
