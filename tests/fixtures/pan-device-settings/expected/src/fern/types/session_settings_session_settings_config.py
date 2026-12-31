

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SessionSettingsSessionSettingsConfig(UniversalBaseModel):
    rematch: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Rematch all sessions on config policy change
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
