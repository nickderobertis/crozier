

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AssistantSchemaResponse(UniversalBaseModel):
    graph_id: typing.Optional[str] = None
    input_schema: typing.Optional[typing.Dict[str, typing.Any]] = None
    output_schema: typing.Optional[typing.Dict[str, typing.Any]] = None
    state_schema: typing.Optional[typing.Dict[str, typing.Any]] = None
    config_schema: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
