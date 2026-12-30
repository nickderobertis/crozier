

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .json_value import JsonValue
from .worker_env_item_kind import WorkerEnvItemKind
from .worker_env_item_source import WorkerEnvItemSource


class WorkerEnvItem(UniversalBaseModel):
    declared_key: typing.Optional[str] = None
    description: typing.Optional[str] = None
    editable: bool
    error: typing.Optional[str] = None
    kind: WorkerEnvItemKind
    name: str
    present: bool
    secret: bool
    source: WorkerEnvItemSource
    value: typing.Optional[JsonValue] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
