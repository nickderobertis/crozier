

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PythonLockedArtifact(UniversalBaseModel):
    name: str
    version: str
    filename: str = pydantic.Field()
    """
    Pure-Python wheel basename; paths and native wheel tags are rejected.
    """

    sha256: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
