

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeTransactionIndicatorsPaymentProcess(UniversalBaseModel):
    """
    Metrics related to the payment process duration and attempts
    """

    total_duration: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="TotalDuration"),
        pydantic.Field(
            alias="TotalDuration", description="Total time in seconds from payment initiation to completion"
        ),
    ] = None
    """
    Total time in seconds from payment initiation to completion
    """

    current_session_attempts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="CurrentSessionAttempts"),
        pydantic.Field(alias="CurrentSessionAttempts", description="Number of payment attempts in the current session"),
    ] = None
    """
    Number of payment attempts in the current session
    """

    current_session_failed_attempts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="CurrentSessionFailedAttempts"),
        pydantic.Field(
            alias="CurrentSessionFailedAttempts", description="Number of failed payment attempts in the current session"
        ),
    ] = None
    """
    Number of failed payment attempts in the current session
    """

    last24hour_attempts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Last24HourAttempts"),
        pydantic.Field(alias="Last24HourAttempts", description="Number of payment attempts in the last 24 hours"),
    ] = None
    """
    Number of payment attempts in the last 24 hours
    """

    last24hour_failed_attempts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Last24HourFailedAttempts"),
        pydantic.Field(
            alias="Last24HourFailedAttempts", description="Number of failed payment attempts in the last 24 hours"
        ),
    ] = None
    """
    Number of failed payment attempts in the last 24 hours
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
