

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ServerVersionResponseDto(UniversalBaseModel):
    major: int = pydantic.Field()
    """
    Major version number
    """

    minor: int = pydantic.Field()
    """
    Minor version number
    """

    patch: int = pydantic.Field()
    """
    Patch version number
    """

    prerelease: typing.Optional[int] = pydantic.Field(default=None)
    """
    Pre-release version number
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
