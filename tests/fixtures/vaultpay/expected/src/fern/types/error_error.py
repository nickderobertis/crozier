

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_error_details_item import ErrorErrorDetailsItem


class ErrorError(UniversalBaseModel):
    code: str = pydantic.Field()
    """
    Machine-readable error code
    """

    message: str = pydantic.Field()
    """
    Human-readable error description
    """

    param: typing.Optional[str] = pydantic.Field(default=None)
    """
    The parameter related to the error
    """

    decline_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Card decline code (card errors only)
    """

    details: typing.Optional[typing.List[ErrorErrorDetailsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
