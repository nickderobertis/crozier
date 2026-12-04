

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ErrorsArrayItem(UniversalBaseModel):
    summary: str = pydantic.Field()
    """
    brief message describing the error
    """

    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    extra information about the error
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
