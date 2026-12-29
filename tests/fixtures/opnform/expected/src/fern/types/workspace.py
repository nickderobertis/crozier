

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Workspace(UniversalBaseModel):
    id: typing.Optional[float] = pydantic.Field(default=None)
    """
    The unique identifier for the workspace.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the workspace.
    """

    icon: typing.Optional[str] = pydantic.Field(default=None)
    """
    The emoji or icon representing the workspace.
    """

    settings: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    General settings for the workspace.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
