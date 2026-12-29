

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BrainObjectVersion(UniversalBaseModel):
    author_uid: typing.Optional[str] = None
    body: str
    id: str
    meta: typing.Dict[str, typing.Any]
    snapshot_at: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
