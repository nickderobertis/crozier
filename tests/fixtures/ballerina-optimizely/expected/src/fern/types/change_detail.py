

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ChangeDetail(UniversalBaseModel):
    after: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Value of the property after modification.
    """

    before: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Value of the property before modification.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human readable description of the change.
    """

    property: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the property modified.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
