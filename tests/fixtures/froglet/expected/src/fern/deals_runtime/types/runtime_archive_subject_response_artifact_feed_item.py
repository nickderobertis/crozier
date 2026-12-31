

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RuntimeArchiveSubjectResponseArtifactFeedItem(UniversalBaseModel):
    sequence: typing.Optional[int] = None
    artifact_hash: typing.Optional[str] = None
    observed_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
