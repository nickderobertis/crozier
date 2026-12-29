

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .adjudication_reason import AdjudicationReason
from .adjudication_type import AdjudicationType
from .date_time import DateTime
from .dispute_lifecycle_stage import DisputeLifecycleStage


class Adjudication(UniversalBaseModel):
    """
    The Adjudication details for the dispute.
    """

    type: AdjudicationType = pydantic.Field()
    """
    The type of adjudication.
    """

    adjudication_time: DateTime = pydantic.Field()
    """
    The date and time when the adjudication was done, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    reason: typing.Optional[AdjudicationReason] = pydantic.Field(default=None)
    """
    The reason for the adjudication type.
    """

    dispute_life_cycle_stage: typing.Optional[DisputeLifecycleStage] = pydantic.Field(default=None)
    """
    The dispute life cycle stage during the adjudication.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
