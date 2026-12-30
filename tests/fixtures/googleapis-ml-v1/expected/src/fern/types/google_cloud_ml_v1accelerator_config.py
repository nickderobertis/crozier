

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_ml_v1accelerator_config_type import GoogleCloudMlV1AcceleratorConfigType


class GoogleCloudMlV1AcceleratorConfig(UniversalBaseModel):
    """
    Represents a hardware accelerator request config. Note that the AcceleratorConfig can be used in both Jobs and Versions. Learn more about [accelerators for training](/ml-engine/docs/using-gpus) and [accelerators for online prediction](/ml-engine/docs/machine-types-online-prediction#gpus).
    """

    count: typing.Optional[str] = pydantic.Field(default=None)
    """
    The number of accelerators to attach to each machine running the job.
    """

    type: typing.Optional[GoogleCloudMlV1AcceleratorConfigType] = pydantic.Field(default=None)
    """
    The type of accelerator to use.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
