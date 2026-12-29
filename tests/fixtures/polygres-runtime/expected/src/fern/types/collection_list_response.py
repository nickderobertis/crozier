

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_collection import ContextCollection


class CollectionListResponse(UniversalBaseModel):
    collections: typing.List[ContextCollection]
    has_more: bool
    next_cursor: typing.Optional[str] = None
    request_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
