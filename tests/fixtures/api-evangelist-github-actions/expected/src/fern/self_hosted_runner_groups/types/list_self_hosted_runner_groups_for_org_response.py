

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.runner_group import RunnerGroup


class ListSelfHostedRunnerGroupsForOrgResponse(UniversalBaseModel):
    total_count: typing.Optional[int] = None
    runner_groups: typing.Optional[typing.List[RunnerGroup]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
