

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PaginationLinks(UniversalBaseModel):
    first: typing.Optional[str] = pydantic.Field(default=None)
    """
    Absolute url/path to the first page of this resource collection.
    """

    last: str = pydantic.Field()
    """
    Absolute url/path to the last page of this resource collection.
    """

    next: typing.Optional[str] = pydantic.Field(default=None)
    """
    Absolute url/path to the next page of this resource collection.
    """

    prev: typing.Optional[str] = pydantic.Field(default=None)
    """
    Absolute url/path to the previous page of this resource collection.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
