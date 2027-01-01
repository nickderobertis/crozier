

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class XMetadata(UniversalBaseModel):
    total_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Returns the total item count of the collection you're querying.
    """

    filter_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Returns the item count of the collection you're querying, taking the current filter/search parameters into account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
