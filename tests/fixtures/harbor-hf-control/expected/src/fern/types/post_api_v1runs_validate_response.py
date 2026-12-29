

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PostApiV1RunsValidateResponse(UniversalBaseModel):
    harbor_revision: str
    tasks: int
    agents: int
    trials: int
    warnings: typing.List[str]
    not_performed: typing.List[str]
    effective_config: typing.Dict[str, typing.Any]
    fingerprint: str
    credentials_available: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
