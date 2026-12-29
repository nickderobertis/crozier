

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dataset_ref import DatasetRef
from .dpd_reference import DpdReference
from .evaluation_config import EvaluationConfig
from .execution_config import ExecutionConfig
from .init_reference import InitReference
from .measurement_config import MeasurementConfig
from .model_spec import ModelSpec
from .pa_reference import PaReference
from .quantization_config import QuantizationConfig
from .resolution_info import ResolutionInfo
from .task_type import TaskType
from .training_config import TrainingConfig


class ResolvedExperimentConfig(UniversalBaseModel):
    """
    Same shape as ``ExperimentConfig`` but every result-affecting default is
    explicit, model parameters are complete, and the checkpoint selection
    metric is set. Produced only by ``opendpd.services.config.resolve``.
    """

    dataset: DatasetRef
    dpd_reference: typing.Optional[DpdReference] = None
    evaluation: typing.Optional[EvaluationConfig] = None
    execution: typing.Optional[ExecutionConfig] = None
    initialization: typing.Optional[InitReference] = None
    measurement: typing.Optional[MeasurementConfig] = None
    model: ModelSpec
    name: typing.Optional[str] = None
    notes: typing.Optional[str] = None
    pa_reference: typing.Optional[PaReference] = None
    quantization: typing.Optional[QuantizationConfig] = None
    recipe_id: typing.Optional[str] = None
    resolution: ResolutionInfo
    schema_version: typing.Optional[int] = None
    task: TaskType
    training: typing.Optional[TrainingConfig] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
