

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TrainingJobResponse(UniversalBaseModel):
    """
    Response model for training job information.
    """

    end_timestamp: typing.Optional[dt.datetime] = None
    environment: str
    id: int
    job_name: str
    sagemaker_job_arn: typing.Optional[str] = None
    start_timestamp: typing.Optional[dt.datetime] = None
    status: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
