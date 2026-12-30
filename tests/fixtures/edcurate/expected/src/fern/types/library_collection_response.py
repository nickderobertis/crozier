

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LibraryCollectionResponse(UniversalBaseModel):
    id: str
    user_id: str
    preset_id: str
    search_query: str
    name: str
    description: typing.Optional[str] = None
    is_public: bool
    clone_count: int
    created_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
