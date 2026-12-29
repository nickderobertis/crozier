

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BillingPlanUsage(UniversalBaseModel):
    """
    Contains statistics of billing plan usage
    """

    interval_end: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="intervalEnd"),
        pydantic.Field(
            alias="intervalEnd",
            description="End of usage period formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT",
        ),
    ] = None
    """
    End of usage period formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    interval_start: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="intervalStart"),
        pydantic.Field(
            alias="intervalStart",
            description="Start of usage period formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT",
        ),
    ] = None
    """
    Start of usage period formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    remaining_pay_as_you_go_credits: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="remainingPayAsYouGoCredits"),
        pydantic.Field(
            alias="remainingPayAsYouGoCredits",
            description="Remaining pay as you go credits are rounded to nearest whole value",
        ),
    ] = None
    """
    Remaining pay as you go credits are rounded to nearest whole value
    """

    remaining_plan_credits: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="remainingPlanCredits"),
        pydantic.Field(
            alias="remainingPlanCredits",
            description="Remaining credits are rounded to nearest whole value associated with a plan",
        ),
    ] = None
    """
    Remaining credits are rounded to nearest whole value associated with a plan
    """

    total_remaining_credits: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalRemainingCredits"),
        pydantic.Field(
            alias="totalRemainingCredits",
            description="Total number of remaining credits (remainingPlanCredits + remainingPayAsYouGoCredits)",
        ),
    ] = None
    """
    Total number of remaining credits (remainingPlanCredits + remainingPayAsYouGoCredits)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
