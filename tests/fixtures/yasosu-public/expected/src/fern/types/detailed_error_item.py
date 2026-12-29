

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DetailedErrorItem(UniversalBaseModel):
    """
    Detailed error information for a specific field or validation issue
    """

    field: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the field that caused the error
    """

    message: str = pydantic.Field()
    """
    Human-readable error message describing the issue
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
