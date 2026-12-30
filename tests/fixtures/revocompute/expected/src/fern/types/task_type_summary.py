

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .task_catalog_access import TaskCatalogAccess


class TaskTypeSummary(UniversalBaseModel):
    name: str
    display_name: str
    category: str
    summary: str
    access: TaskCatalogAccess
    detail_url: str
    parameters_url: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
