

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ThreadStateResponse(UniversalBaseModel):
    values: typing.Optional[typing.Dict[str, typing.Any]] = None
    next: typing.Optional[typing.List[str]] = None
    tasks: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    created_at: typing.Optional[int] = None
    checkpoint_id: typing.Optional[str] = None
    checkpoint_ns: typing.Optional[str] = None
    parent_config: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
