

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_ml_v1trial import GoogleCloudMlV1Trial


class GoogleCloudMlV1ListTrialsResponse(UniversalBaseModel):
    """
    The response message for the ListTrials method.
    """

    trials: typing.Optional[typing.List[GoogleCloudMlV1Trial]] = pydantic.Field(default=None)
    """
    The trials associated with the study.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
