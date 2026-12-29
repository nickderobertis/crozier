

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ArtifactWorkflowRun(UniversalBaseModel):
    id: typing.Optional[int] = None
    repository_id: typing.Optional[int] = None
    head_repository_id: typing.Optional[int] = None
    head_branch: typing.Optional[str] = None
    head_sha: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
