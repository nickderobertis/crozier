

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UpdateConfigTomlResponse(UniversalBaseModel):
    """
    Response after updating config.toml.
    """

    success: bool = pydantic.Field()
    """
    Whether the update was successful
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error message if failed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
