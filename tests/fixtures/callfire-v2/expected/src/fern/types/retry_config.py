

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RetryConfig(UniversalBaseModel):
    """
    Retry configuration will help you to resend a call or text if it was not delivered first time
    """

    max_attempts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxAttempts"),
        pydantic.Field(alias="maxAttempts", description="Maximum number of retry attempts. Default value: 1"),
    ] = None
    """
    Maximum number of retry attempts. Default value: 1
    """

    minutes_between_attempts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="minutesBetweenAttempts"),
        pydantic.Field(
            alias="minutesBetweenAttempts", description="A number of minutes between retry attempts. Default value: 60"
        ),
    ] = None
    """
    A number of minutes between retry attempts. Default value: 60
    """

    retry_phone_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="retryPhoneTypes"),
        pydantic.Field(
            alias="retryPhoneTypes",
            description="A list of phone number types to retry. Available values: FIRST_NUMBER, HOME_PHONE, WORK_PHONE, MOBILE_PHONE",
        ),
    ] = None
    """
    A list of phone number types to retry. Available values: FIRST_NUMBER, HOME_PHONE, WORK_PHONE, MOBILE_PHONE
    """

    retry_results: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="retryResults"),
        pydantic.Field(
            alias="retryResults",
            description="List of result states when a call/text should be addressed to this contact again. Supports any combination of result statuses. Available values: LA, BUSY, AM, NO_ANS, SENT, RECEIVED, etc. See [call/text states and results](https://developers.callfire.com/results-responses-errors.html)",
        ),
    ] = None
    """
    List of result states when a call/text should be addressed to this contact again. Supports any combination of result statuses. Available values: LA, BUSY, AM, NO_ANS, SENT, RECEIVED, etc. See [call/text states and results](https://developers.callfire.com/results-responses-errors.html)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
