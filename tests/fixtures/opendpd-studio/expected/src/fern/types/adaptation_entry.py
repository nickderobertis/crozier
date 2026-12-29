

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .adaptation_entry_task import AdaptationEntryTask
from .model_spec import ModelSpec
from .training_config import TrainingConfig


class AdaptationEntry(UniversalBaseModel):
    """
    A method: a PA model, or a DPD model that goes through the PA entry's model of the same condition and seed.
    """

    entry_id: str
    model: ModelSpec
    pa_entry: typing.Optional[str] = None
    recipe_id: typing.Optional[str] = None
    task: AdaptationEntryTask
    training: TrainingConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
