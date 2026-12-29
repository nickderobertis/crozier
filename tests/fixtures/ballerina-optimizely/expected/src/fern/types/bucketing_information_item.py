

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BucketingInformationItem(UniversalBaseModel):
    campaign_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier of the Campaign
    """

    experiment_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier of the Experiment
    """

    is_holdback: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is the visitor bucketed into a variation or a holdback
    """

    timestamp: typing.Optional[int] = pydantic.Field(default=None)
    """
    The timestamp of the bucketing decision on the client side
    """

    variation_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier of the Variation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
