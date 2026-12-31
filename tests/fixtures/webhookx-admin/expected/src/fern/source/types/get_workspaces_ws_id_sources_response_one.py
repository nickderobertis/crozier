

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.source import Source


class GetWorkspacesWsIdSourcesResponseOne(UniversalBaseModel):
    data: typing.Optional[typing.List[Source]] = pydantic.Field(default=None)
    """
    List of resources
    """

    next: typing.Optional[str] = pydantic.Field(default=None)
    """
    URI to next page when available.
    """

    prev: typing.Optional[str] = pydantic.Field(default=None)
    """
    URI to previous page when available.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
