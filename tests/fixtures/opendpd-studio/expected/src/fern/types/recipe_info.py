

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_spec import ModelSpec
from .task_type import TaskType
from .training_config import TrainingConfig


class RecipeInfo(UniversalBaseModel):
    description: str
    expected_duration: str
    limits: str
    model: ModelSpec
    purpose: str
    recipe_id: str
    task: TaskType
    title: str
    training: TrainingConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
