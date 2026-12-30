

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .task_catalog_categories_item import TaskCatalogCategoriesItem
from .task_type_summary import TaskTypeSummary


class TaskCatalog(UniversalBaseModel):
    version: int
    categories: typing.List[TaskCatalogCategoriesItem]
    task_types: typing.List[TaskTypeSummary]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
