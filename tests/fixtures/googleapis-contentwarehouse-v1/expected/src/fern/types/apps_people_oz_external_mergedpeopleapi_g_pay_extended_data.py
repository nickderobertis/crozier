

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_product_profile_failure import (
    AppsPeopleOzExternalMergedpeopleapiProductProfileFailure,
)


class AppsPeopleOzExternalMergedpeopleapiGPayExtendedData(UniversalBaseModel):
    """
    Extension data for use in GPay Product Profile. go/gpay-product-profile-1-pager Contact: profiles-eng-fe@google.com
    """

    failure: typing.Optional[AppsPeopleOzExternalMergedpeopleapiProductProfileFailure] = pydantic.Field(default=None)
    """
    Failure type if there is an error when fetching product profile data.
    """

    international_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="internationalNumber"),
        pydantic.Field(
            alias="internationalNumber",
            description='A number in international format including the country code that is made user readable by including formatting such as spaces. Example: "+41 44 668 1800" DEPRECATED: A user\'s phone number should be masked and not in an international format',
        ),
    ] = None
    """
    A number in international format including the country code that is made user readable by including formatting such as spaces. Example: "+41 44 668 1800" DEPRECATED: A user's phone number should be masked and not in an international format
    """

    masked_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="maskedNumber"),
        pydantic.Field(
            alias="maskedNumber",
            description="The masked string of a user's phone number The number will be obfucsated with * except the last 4 digits. Refer to: //java/com/google/nbu/paisa/common/PhoneNumberMasker.java",
        ),
    ] = None
    """
    The masked string of a user's phone number The number will be obfucsated with * except the last 4 digits. Refer to: //java/com/google/nbu/paisa/common/PhoneNumberMasker.java
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
