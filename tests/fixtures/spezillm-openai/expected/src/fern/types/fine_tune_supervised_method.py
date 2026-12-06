

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fine_tune_supervised_method_hyperparameters import FineTuneSupervisedMethodHyperparameters


class FineTuneSupervisedMethod(UniversalBaseModel):
    """
    Configuration for the supervised fine-tuning method.
    """

    hyperparameters: typing.Optional[FineTuneSupervisedMethodHyperparameters] = pydantic.Field(default=None)
    """
    The hyperparameters used for the fine-tuning job.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
