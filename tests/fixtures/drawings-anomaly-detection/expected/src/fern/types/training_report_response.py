

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TrainingReportResponse(UniversalBaseModel):
    """
    Response model for training report information.
    """

    best_epoch: int
    created_timestamp: dt.datetime
    final_loss: float
    id: int
    model_parameters_path: str
    report_file_path: str
    training_time_seconds: float
    validation_accuracy: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
