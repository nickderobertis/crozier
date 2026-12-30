

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsMediaRentalInfo(UniversalBaseModel):
    activate_period_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="activatePeriodSec"),
        pydantic.Field(alias="activatePeriodSec", description="Time period for users to continue watching."),
    ] = None
    """
    Time period for users to continue watching.
    """

    grant_period_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="grantPeriodSec"),
        pydantic.Field(alias="grantPeriodSec", description="Time period for users to begin watching."),
    ] = None
    """
    Time period for users to begin watching.
    """

    purchase_timestamp_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="purchaseTimestampSec"),
        pydantic.Field(alias="purchaseTimestampSec", description="The time at which the item is purchased."),
    ] = None
    """
    The time at which the item is purchased.
    """

    valid_until_timestamp_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="validUntilTimestampSec"),
        pydantic.Field(alias="validUntilTimestampSec", description="Time until which ownership is granted"),
    ] = None
    """
    Time until which ownership is granted
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
