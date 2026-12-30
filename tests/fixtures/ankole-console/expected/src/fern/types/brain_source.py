

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BrainSource(UniversalBaseModel):
    archived_at: typing.Optional[str] = None
    default_audience_scope: typing.Optional[str] = None
    id: str
    kind: str
    last_sync_at: typing.Optional[str] = None
    name: str
    upstream_id: str
    upstream_revision: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
