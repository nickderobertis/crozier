

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ScepProfilesScepChallengeFixed(UniversalBaseModel):
    fixed: typing.Optional[str] = pydantic.Field(default=None)
    """
    Challenge to use for SCEP server on mobile clients
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
