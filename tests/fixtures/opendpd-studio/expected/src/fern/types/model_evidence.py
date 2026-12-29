

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_evidence_role import ModelEvidenceRole
from .model_evidence_training_path import ModelEvidenceTrainingPath
from .model_spec import ModelSpec


class ModelEvidence(UniversalBaseModel):
    execution_semantics: typing.Optional[str] = None
    lookahead_samples: typing.Optional[int] = None
    model: ModelSpec
    n_parameters: typing.Optional[int] = None
    role: ModelEvidenceRole
    run_id: typing.Optional[str] = None
    training_path: typing.Optional[ModelEvidenceTrainingPath] = None
    weights_sha256: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
