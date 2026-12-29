

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RouteMatch(UniversalBaseModel):
    path_prefix: typing.Optional[str] = pydantic.Field(default=None)
    """
    Path prefix to match
    """

    path_exact: typing.Optional[str] = pydantic.Field(default=None)
    """
    Exact path to match
    """

    path_regex: typing.Optional[str] = pydantic.Field(default=None)
    """
    Path regex to match
    """

    headers: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Header exact matches
    """

    methods: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    HTTP methods to match
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
