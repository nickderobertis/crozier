

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_ranking_params_priority import EnterpriseTopazSidekickRankingParamsPriority
from .enterprise_topaz_sidekick_ranking_params_type import EnterpriseTopazSidekickRankingParamsType


class EnterpriseTopazSidekickRankingParams(UniversalBaseModel):
    """
    Ranking params.
    """

    end_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTimeMs"),
        pydantic.Field(
            alias="endTimeMs",
            description="The end-time that this object will expect to occur. If the type is marked as FIXED, then this end-time will persist after bidding. If the type is marked as FLEXIBLE, this field is NOT expected to be filled and will be filled in after it has won a bid. Expected to be set when type is set to FIXED.",
        ),
    ] = None
    """
    The end-time that this object will expect to occur. If the type is marked as FIXED, then this end-time will persist after bidding. If the type is marked as FLEXIBLE, this field is NOT expected to be filled and will be filled in after it has won a bid. Expected to be set when type is set to FIXED.
    """

    priority: typing.Optional[EnterpriseTopazSidekickRankingParamsPriority] = pydantic.Field(default=None)
    """
    The priority to determine between objects that have the same start_time_ms The lower-value of priority == ranked higher. Max-priority = 0. Expected to be set for all types.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The score of the card to be used to break priority-ties
    """

    span_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="spanMs"),
        pydantic.Field(
            alias="spanMs",
            description="The span that this card will take in the stream Expected to be set when type is set to FLEXIBLE.",
        ),
    ] = None
    """
    The span that this card will take in the stream Expected to be set when type is set to FLEXIBLE.
    """

    start_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTimeMs"),
        pydantic.Field(
            alias="startTimeMs",
            description="The start-time that this object will bid-for If the type is marked as FIXED, then this start-time will persist after bidding. If the type is marked as FLEXIBLE, then it will occur at the given time or sometime after the requested time. Expected to be set for all types.",
        ),
    ] = None
    """
    The start-time that this object will bid-for If the type is marked as FIXED, then this start-time will persist after bidding. If the type is marked as FLEXIBLE, then it will occur at the given time or sometime after the requested time. Expected to be set for all types.
    """

    type: typing.Optional[EnterpriseTopazSidekickRankingParamsType] = pydantic.Field(default=None)
    """
    The packing type of this object.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
