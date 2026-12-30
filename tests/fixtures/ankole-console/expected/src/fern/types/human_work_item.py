

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HumanWorkItem(UniversalBaseModel):
    agent_uid: str
    authorization_kind: str
    human_access_version: typing.Optional[int] = None
    human_uid: typing.Optional[str] = None
    id: str
    kind: str
    status: str
    updated_at: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
