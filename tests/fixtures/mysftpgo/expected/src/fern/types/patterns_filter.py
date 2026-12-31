

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PatternsFilter(UniversalBaseModel):
    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    exposed virtual path, if no other specific filter is defined, the filter applies for sub directories too. For example if filters are defined for the paths "/" and "/sub" then the filters for "/" are applied for any file outside the "/sub" directory
    """

    allowed_patterns: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    list of, case insensitive, allowed shell like file patterns.
    """

    denied_patterns: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    list of, case insensitive, denied shell like file patterns. Denied patterns are evaluated before the allowed ones
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
