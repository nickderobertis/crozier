

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NodeCapabilitiesFaas(UniversalBaseModel):
    jobs_api: typing.Optional[bool] = None
    async_jobs: typing.Optional[bool] = None
    idempotency_keys: typing.Optional[bool] = None
    runtimes: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
