

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CollectionUpdateRequest(UniversalBaseModel):
    default_vector_name: typing.Optional[str] = None
    max_search_limit: typing.Optional[int] = None
    result_columns: typing.Optional[typing.List[str]] = None
    text_column: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
