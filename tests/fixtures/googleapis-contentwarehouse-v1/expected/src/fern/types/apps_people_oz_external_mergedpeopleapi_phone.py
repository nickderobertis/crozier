

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_field_emergency_info import (
    AppsPeopleOzExternalMergedpeopleapiFieldEmergencyInfo,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_phone_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiPhoneExtendedData,
)


class AppsPeopleOzExternalMergedpeopleapiPhone(UniversalBaseModel):
    canonicalized_form: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalizedForm"),
        pydantic.Field(
            alias="canonicalizedForm",
            description="Canonicalized form that follows ITU-T E.164 international public telecommunication numbering plan.",
        ),
    ] = None
    """
    Canonicalized form that follows ITU-T E.164 international public telecommunication numbering plan.
    """

    emergency_info: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiFieldEmergencyInfo],
        FieldMetadata(alias="emergencyInfo"),
        pydantic.Field(
            alias="emergencyInfo", description="Emergency information. See go/emergency-trusted-contacts-papi."
        ),
    ] = None
    """
    Emergency information. See go/emergency-trusted-contacts-papi.
    """

    extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPhoneExtendedData],
        FieldMetadata(alias="extendedData"),
        pydantic.Field(
            alias="extendedData",
            description="Read-only. Field requested by specifying `HANGOUTS_PHONE_DATA` in `extension_set.extension_names`.",
        ),
    ] = None
    """
    Read-only. Field requested by specifying `HANGOUTS_PHONE_DATA` in `extension_set.extension_names`.
    """

    formatted_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formattedType"),
        pydantic.Field(
            alias="formattedType",
            description="The `type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.",
        ),
    ] = None
    """
    The `type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of the phone number. The type can be free form or one of these predefined values: * `home` * `work` * `mobile` * `homeFax` * `workFax` * `otherFax` * `pager` * `workMobile` * `workPager` * `main` * `googleVoice` * `other`
    """

    uri: typing.Optional[str] = None
    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
