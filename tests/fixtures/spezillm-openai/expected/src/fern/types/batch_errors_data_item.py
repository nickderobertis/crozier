

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BatchErrorsDataItem(UniversalBaseModel):
    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    An error code identifying the error type.
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable message providing more details about the error.
    """

    param: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the parameter that caused the error, if applicable.
    """

    line: typing.Optional[int] = pydantic.Field(default=None)
    """
    The line number of the input file where the error occurred, if applicable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
