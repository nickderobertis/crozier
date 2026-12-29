

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Program(UniversalBaseModel):
    """
    A released program with a specific version
    """

    id: str = pydantic.Field()
    """
    Resource identifier
    """

    version: str = pydantic.Field()
    """
    Semantic version number of the resource
    """

    title: str = pydantic.Field()
    """
    Human readable name
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the resource
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to get this resource
    """

    version_display: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
