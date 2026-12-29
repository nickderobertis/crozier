

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experiment_config import ExperimentConfig


class SweepMethod(UniversalBaseModel):
    config: typing.Optional[ExperimentConfig] = None
    entry_id: str
    pa_entry: typing.Optional[str] = None
    recipe_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
