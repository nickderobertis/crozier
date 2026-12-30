

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_email_certificate import (
    AppsPeopleOzExternalMergedpeopleapiEmailCertificate,
)
from .apps_people_oz_external_mergedpeopleapi_email_classification import (
    AppsPeopleOzExternalMergedpeopleapiEmailClassification,
)
from .apps_people_oz_external_mergedpeopleapi_email_contact_group_preference import (
    AppsPeopleOzExternalMergedpeopleapiEmailContactGroupPreference,
)
from .apps_people_oz_external_mergedpeopleapi_email_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiEmailExtendedData,
)
from .apps_people_oz_external_mergedpeopleapi_email_signup_email_metadata import (
    AppsPeopleOzExternalMergedpeopleapiEmailSignupEmailMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiEmail(UniversalBaseModel):
    certificate: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiEmailCertificate]] = None
    classification: typing.Optional[AppsPeopleOzExternalMergedpeopleapiEmailClassification] = None
    contact_group_preference: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiEmailContactGroupPreference]],
        FieldMetadata(alias="contactGroupPreference"),
        pydantic.Field(
            alias="contactGroupPreference",
            description="To read or update, use the CONTACT_GROUP_PREFERENCE mask field.",
        ),
    ] = None
    """
    To read or update, use the CONTACT_GROUP_PREFERENCE mask field.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ] = None
    extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiEmailExtendedData],
        FieldMetadata(alias="extendedData"),
        pydantic.Field(alias="extendedData"),
    ] = None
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
    signup_email_metadata: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiEmailSignupEmailMetadata],
        FieldMetadata(alias="signupEmailMetadata"),
        pydantic.Field(alias="signupEmailMetadata"),
    ] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of the email address. The type can be free form or one of these predefined values: * `home` * `work` * `other`
    """

    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
