

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DependencyVersion(UniversalBaseModel):
    """
    Version criteria for selecting a dependency
    """

    ranges: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Array of allowed version ranges (semver format)
    """

    prereleases: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether prerelease versions are allowed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
