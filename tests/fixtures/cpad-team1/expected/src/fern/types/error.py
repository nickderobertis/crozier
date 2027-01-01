

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Error(UniversalBaseModel):
    """
    General error
    """

    status: typing.Optional[str] = None
    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error title
    """

    detail: typing.Optional[str] = pydantic.Field(default=None)
    """
    Detailed description of the error
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
