

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .version_object import VersionObject


class ServiceObject(UniversalBaseModel):
    """
    Services and version numbers
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of service
    """

    version: typing.Optional[VersionObject] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
