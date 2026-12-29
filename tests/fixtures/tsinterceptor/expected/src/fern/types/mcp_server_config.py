

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class McpServerConfig_Stdio(UniversalBaseModel):
    type: typing.Literal["stdio"] = "stdio"
    command: str
    args: typing.Optional[typing.List[str]] = None
    env: typing.Optional[typing.Dict[str, str]] = None
    direct: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class McpServerConfig_Sse(UniversalBaseModel):
    type: typing.Literal["sse"] = "sse"
    url: str
    headers: typing.Optional[typing.Dict[str, str]] = None
    direct: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class McpServerConfig_Streamable(UniversalBaseModel):
    type: typing.Literal["streamable"] = "streamable"
    url: str
    headers: typing.Optional[typing.Dict[str, str]] = None
    direct: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


McpServerConfig = typing_extensions.Annotated[
    typing.Union[McpServerConfig_Stdio, McpServerConfig_Sse, McpServerConfig_Streamable],
    pydantic.Field(discriminator="type"),
]
