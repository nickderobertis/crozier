

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.self_hosted_runner import SelfHostedRunner


class ListSelfHostedRunnersForRepoResponse(UniversalBaseModel):
    total_count: typing.Optional[int] = None
    runners: typing.Optional[typing.List[SelfHostedRunner]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
