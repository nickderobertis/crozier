

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_age_range_type_age_of_consent_status import (
    AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeOfConsentStatus,
)
from .apps_people_oz_external_mergedpeopleapi_age_range_type_age_range import (
    AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeRange,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiAgeRangeType(UniversalBaseModel):
    """
    Please read go/people-api-howto:age on how to get age data. Message for the `Person.age_range_repeated` field. Replaces the existing `Person.age_range` field.
    """

    age_in_years: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ageInYears"),
        pydantic.Field(
            alias="ageInYears",
            description="Please read go/people-api-howto:age on how to get age data. Age of the user. The field is set based on profile storage fields such as account birthday. If the source fields are not present, `age_in_years` will be left unset.",
        ),
    ] = None
    """
    Please read go/people-api-howto:age on how to get age data. Age of the user. The field is set based on profile storage fields such as account birthday. If the source fields are not present, `age_in_years` will be left unset.
    """

    age_of_consent_status: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeOfConsentStatus],
        FieldMetadata(alias="ageOfConsentStatus"),
        pydantic.Field(
            alias="ageOfConsentStatus",
            description="Deprecated. Use go/supervised-accounts#capabilities-for-child-accounts instead. Denotes whether the user is under the region based Age of Consent. The user's region is based on ClientUserInfo.GlobalTos.AgreedLocation The age is inferred from Birthday field or CertifiedBornBefore field. The region based AoC is specified at go/aoc.",
        ),
    ] = None
    """
    Deprecated. Use go/supervised-accounts#capabilities-for-child-accounts instead. Denotes whether the user is under the region based Age of Consent. The user's region is based on ClientUserInfo.GlobalTos.AgreedLocation The age is inferred from Birthday field or CertifiedBornBefore field. The region based AoC is specified at go/aoc.
    """

    age_range: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAgeRangeTypeAgeRange],
        FieldMetadata(alias="ageRange"),
        pydantic.Field(
            alias="ageRange",
            description="Deprecated. Please read go/people-api-howto:age on how to get age data. Age range is populated based on `account_birthday` and `certified_born_before`, which may not be set for dasher users.",
        ),
    ] = None
    """
    Deprecated. Please read go/people-api-howto:age on how to get age data. Age range is populated based on `account_birthday` and `certified_born_before`, which may not be set for dasher users.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
