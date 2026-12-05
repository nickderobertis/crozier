

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fine_tune_dpo_method_hyperparameters_batch_size import FineTuneDpoMethodHyperparametersBatchSize
from .fine_tune_dpo_method_hyperparameters_beta import FineTuneDpoMethodHyperparametersBeta
from .fine_tune_dpo_method_hyperparameters_learning_rate_multiplier import (
    FineTuneDpoMethodHyperparametersLearningRateMultiplier,
)
from .fine_tune_dpo_method_hyperparameters_n_epochs import FineTuneDpoMethodHyperparametersNEpochs


class FineTuneDpoMethodHyperparameters(UniversalBaseModel):
    """
    The hyperparameters used for the fine-tuning job.
    """

    beta: typing.Optional[FineTuneDpoMethodHyperparametersBeta] = pydantic.Field(default=None)
    """
    The beta value for the DPO method. A higher beta value will increase the weight of the penalty between the policy and reference model.
    """

    batch_size: typing.Optional[FineTuneDpoMethodHyperparametersBatchSize] = pydantic.Field(default=None)
    """
    Number of examples in each batch. A larger batch size means that model parameters are updated less frequently, but with lower variance.
    """

    learning_rate_multiplier: typing.Optional[FineTuneDpoMethodHyperparametersLearningRateMultiplier] = pydantic.Field(
        default=None
    )
    """
    Scaling factor for the learning rate. A smaller learning rate may be useful to avoid overfitting.
    """

    n_epochs: typing.Optional[FineTuneDpoMethodHyperparametersNEpochs] = pydantic.Field(default=None)
    """
    The number of epochs to train the model for. An epoch refers to one full cycle through the training dataset.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
