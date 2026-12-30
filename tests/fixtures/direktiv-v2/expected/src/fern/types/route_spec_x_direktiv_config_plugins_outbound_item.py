

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RouteSpecXDirektivConfigPluginsOutboundItem(UniversalBaseModel):
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    name of the outbound plugin
    """

    configuration: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    configuration for the plugin. can be of any type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
