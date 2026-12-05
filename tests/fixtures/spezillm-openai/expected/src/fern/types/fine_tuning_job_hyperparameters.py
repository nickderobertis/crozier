

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fine_tuning_job_hyperparameters_batch_size import FineTuningJobHyperparametersBatchSize
from .fine_tuning_job_hyperparameters_learning_rate_multiplier import FineTuningJobHyperparametersLearningRateMultiplier
from .fine_tuning_job_hyperparameters_n_epochs import FineTuningJobHyperparametersNEpochs


class FineTuningJobHyperparameters(UniversalBaseModel):
    """
    The hyperparameters used for the fine-tuning job. This value will only be returned when running `supervised` jobs.
    """

    batch_size: typing.Optional[FineTuningJobHyperparametersBatchSize] = pydantic.Field(default=None)
    """
    Number of examples in each batch. A larger batch size means that model parameters
    are updated less frequently, but with lower variance.
    """

    learning_rate_multiplier: typing.Optional[FineTuningJobHyperparametersLearningRateMultiplier] = pydantic.Field(
        default=None
    )
    """
    Scaling factor for the learning rate. A smaller learning rate may be useful to avoid
    overfitting.
    """

    n_epochs: typing.Optional[FineTuningJobHyperparametersNEpochs] = pydantic.Field(default=None)
    """
    The number of epochs to train the model for. An epoch refers to one full cycle
    through the training dataset.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
