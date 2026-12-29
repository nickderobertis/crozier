

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VariableRead(UniversalBaseModel):
    id: str
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the variable
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of the variable
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    Encrypted value of the variable
    """

    default_fields: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Default fields for the variable
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
