

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.artifact import Artifact


class ListWorkflowRunArtifactsResponse(UniversalBaseModel):
    total_count: typing.Optional[int] = None
    artifacts: typing.Optional[typing.List[Artifact]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
