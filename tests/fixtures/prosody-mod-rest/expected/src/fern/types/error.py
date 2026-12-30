

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_condition import ErrorCondition
from .error_type import ErrorType


class Error(UniversalBaseModel):
    """
    Description of something gone wrong. See the Stanza Errors section in RFC 6120.
    """

    type: typing.Optional[ErrorType] = pydantic.Field(default=None)
    """
    General category of error
    """

    condition: typing.Optional[ErrorCondition] = pydantic.Field(default=None)
    """
    Specific error condition.
    """

    code: typing.Optional[int] = pydantic.Field(default=None)
    """
    Legacy numeric error code. Similar to HTTP status codes.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of error intended for human eyes.
    """

    by: typing.Optional[str] = pydantic.Field(default=None)
    """
    Originator of the error, when different from the stanza @from attribute
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
