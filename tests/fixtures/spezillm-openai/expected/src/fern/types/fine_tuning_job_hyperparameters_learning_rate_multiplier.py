

import typing

from .fine_tuning_job_hyperparameters_learning_rate_multiplier_zero import (
    FineTuningJobHyperparametersLearningRateMultiplierZero,
)

FineTuningJobHyperparametersLearningRateMultiplier = typing.Union[
    FineTuningJobHyperparametersLearningRateMultiplierZero, float
]
