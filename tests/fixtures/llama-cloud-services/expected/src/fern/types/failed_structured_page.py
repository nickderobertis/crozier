

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FailedStructuredPage(UniversalBaseModel):
    page_number: int = pydantic.Field()
    """
    Page number of the document
    """

    error: str = pydantic.Field()
    """
    Error message describing the failure
    """

    success: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Failure indicator
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
