

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MatterConfiguration(UniversalBaseModel):
    """
    Unites matter specific settings and information.
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Matter version.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
