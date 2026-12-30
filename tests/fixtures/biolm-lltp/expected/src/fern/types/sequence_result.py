

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .artifact import Artifact
from .entity import Entity
from .metric import Metric
from .sequence_result_parameters_value import SequenceResultParametersValue


class SequenceResult(UniversalBaseModel):
    entity: Entity
    parameters: typing.Optional[typing.Dict[str, SequenceResultParametersValue]] = None
    metrics: typing.Optional[typing.Dict[str, Metric]] = None
    tags: typing.Optional[typing.Dict[str, str]] = None
    artifacts: typing.Optional[typing.Dict[str, Artifact]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
