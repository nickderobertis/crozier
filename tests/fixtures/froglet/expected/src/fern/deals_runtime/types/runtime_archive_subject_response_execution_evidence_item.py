

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RuntimeArchiveSubjectResponseExecutionEvidenceItem(UniversalBaseModel):
    evidence_id: typing.Optional[int] = None
    subject_kind: typing.Optional[str] = None
    subject_id: typing.Optional[str] = None
    evidence_kind: typing.Optional[str] = None
    content_hash: typing.Optional[str] = None
    created_at: typing.Optional[int] = None
    content: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
