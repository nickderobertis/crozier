

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .links import Links
from .registered_function_job_collection import RegisteredFunctionJobCollection


class PageRegisteredFunctionJobCollection(UniversalBaseModel):
    items: typing.List[RegisteredFunctionJobCollection]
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
