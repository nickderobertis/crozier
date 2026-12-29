

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class JobErrorItem(UniversalBaseModel):
    """
    The job error items.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The code intended for programmatic access.
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    The message that describes the error in detail.
    """

    recommendations: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The recommended actions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
