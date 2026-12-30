

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AssistantVersionResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    assistant_id: typing.Optional[str] = None
    version: typing.Optional[int] = None
    graph_id: typing.Optional[str] = None
    config: typing.Optional[typing.Dict[str, typing.Any]] = None
    context: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    created_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
