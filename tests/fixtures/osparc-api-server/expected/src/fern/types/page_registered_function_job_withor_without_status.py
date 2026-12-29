

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .links import Links
from .page_registered_function_job_withor_without_status_items_item import (
    PageRegisteredFunctionJobWithorWithoutStatusItemsItem,
)


class PageRegisteredFunctionJobWithorWithoutStatus(UniversalBaseModel):
    items: typing.List[PageRegisteredFunctionJobWithorWithoutStatusItemsItem]
    total: int
    limit: int
    offset: int
    links: typing.Optional[Links] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
