

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AssistantResponse(UniversalBaseModel):
    assistant_id: typing.Optional[str] = None
    graph_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    model: typing.Optional[str] = None
    instructions: typing.Optional[str] = None
    tools: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    config: typing.Optional[typing.Dict[str, typing.Any]] = None
    context: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    version: typing.Optional[int] = None
    created_at: typing.Optional[int] = None
    updated_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
