

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .agent_info import AgentInfo
from .app_info_language import AppInfoLanguage


class AppInfo(UniversalBaseModel):
    name: str
    root_agent_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="rootAgentName"), pydantic.Field(alias="rootAgentName")
    ]
    description: str
    language: AppInfoLanguage
    is_computer_use: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isComputerUse"), pydantic.Field(alias="isComputerUse")
    ] = None
    agents: typing.Optional[typing.Dict[str, typing.Optional[AgentInfo]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(AppInfo)
