

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ScopeInfo(UniversalBaseModel):
    key: typing.Optional[str] = None
    name: typing.Optional[str] = None
    roles: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Allowed roles for the scope
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the scope
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
