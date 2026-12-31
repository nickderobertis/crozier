

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.signed_artifact import SignedArtifact


class RuntimeArchiveSubjectResponseArtifactDocumentsItem(UniversalBaseModel):
    artifact_hash: typing.Optional[str] = None
    payload_hash: typing.Optional[str] = None
    artifact_kind: typing.Optional[str] = None
    actor_id: typing.Optional[str] = None
    created_at: typing.Optional[int] = None
    document: typing.Optional[SignedArtifact] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
