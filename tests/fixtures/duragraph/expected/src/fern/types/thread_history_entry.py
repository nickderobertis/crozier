

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ThreadHistoryEntry(UniversalBaseModel):
    checkpoint_id: typing.Optional[str] = None
    parent_checkpoint_id: typing.Optional[str] = None
    values: typing.Optional[typing.Dict[str, typing.Any]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    created_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
