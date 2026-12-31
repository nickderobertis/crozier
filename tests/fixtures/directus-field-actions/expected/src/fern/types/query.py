

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Query(UniversalBaseModel):
    fields: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Control what fields are being returned in the object.
    """

    filter: typing.Optional[typing.Dict[str, typing.Any]] = None
    search: typing.Optional[str] = pydantic.Field(default=None)
    """
    Filter by items that contain the given search query in one of their fields.
    """

    sort: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    How to sort the returned items.
    """

    limit: typing.Optional[float] = pydantic.Field(default=None)
    """
    Set the maximum number of items that will be returned
    """

    offset: typing.Optional[float] = pydantic.Field(default=None)
    """
    How many items to skip when fetching data.
    """

    page: typing.Optional[float] = pydantic.Field(default=None)
    """
    Cursor for use in pagination. Often used in combination with limit.
    """

    deep: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Deep allows you to set any of the other query parameters on a nested relational dataset.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
