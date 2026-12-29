

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_debtor_indicators_user_behavior_scroll_behavior_direction import (
    AeDebtorIndicatorsUserBehaviorScrollBehaviorDirection,
)


class AeDebtorIndicatorsUserBehaviorScrollBehavior(UniversalBaseModel):
    direction: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsUserBehaviorScrollBehaviorDirection],
        FieldMetadata(alias="Direction"),
        pydantic.Field(alias="Direction"),
    ] = None
    speed: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="Speed"),
        pydantic.Field(alias="Speed", description="Average scroll speed in pixels per second"),
    ] = None
    """
    Average scroll speed in pixels per second
    """

    frequency: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="Frequency"),
        pydantic.Field(alias="Frequency", description="Number of scroll events per minute"),
    ] = None
    """
    Number of scroll events per minute
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
