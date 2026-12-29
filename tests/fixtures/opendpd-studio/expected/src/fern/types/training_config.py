

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .training_config_loss import TrainingConfigLoss
from .training_config_optimizer import TrainingConfigOptimizer
from .training_config_reproducibility import TrainingConfigReproducibility


class TrainingConfig(UniversalBaseModel):
    """
    Defaults mirror the Studio full-training preset (arguments.py); they are the
    single source of defaults for every entry point.
    """

    batch_size: typing.Optional[int] = None
    batch_size_eval: typing.Optional[int] = None
    decay_factor: typing.Optional[float] = None
    epochs: typing.Optional[int] = None
    eval_test: typing.Optional[bool] = None
    eval_val: typing.Optional[bool] = None
    frame_length: typing.Optional[int] = None
    frame_stride: typing.Optional[int] = None
    grad_clip: typing.Optional[float] = None
    learning_rate: typing.Optional[float] = None
    loss: typing.Optional[TrainingConfigLoss] = None
    lr_end: typing.Optional[float] = None
    lr_schedule: typing.Optional[bool] = None
    optimizer: typing.Optional[TrainingConfigOptimizer] = None
    patience: typing.Optional[int] = None
    reproducibility: typing.Optional[TrainingConfigReproducibility] = None
    seed: typing.Optional[int] = None
    train_samples: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
