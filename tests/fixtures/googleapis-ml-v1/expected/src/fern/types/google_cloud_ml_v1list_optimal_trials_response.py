

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_ml_v1trial import GoogleCloudMlV1Trial


class GoogleCloudMlV1ListOptimalTrialsResponse(UniversalBaseModel):
    """
    The response message for the ListOptimalTrials method.
    """

    trials: typing.Optional[typing.List[GoogleCloudMlV1Trial]] = pydantic.Field(default=None)
    """
    The pareto-optimal trials for multiple objective study or the optimal trial for single objective study. The definition of pareto-optimal can be checked in wiki page. https://en.wikipedia.org/wiki/Pareto_efficiency
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
