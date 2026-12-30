

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.saved_search_with_includes import SavedSearchWithIncludes


class ListSearchesResponse(UniversalBaseModel):
    success: bool
    searches: typing.List[SavedSearchWithIncludes]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
