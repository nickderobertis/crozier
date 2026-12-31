

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dependency_version import DependencyVersion


class Dependency(UniversalBaseModel):
    """
    A dependency on another bundle
    """

    bundle: str = pydantic.Field()
    """
    A reference to a bundle (REGISTRY/NAME format)
    """

    version: typing.Optional[DependencyVersion] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
