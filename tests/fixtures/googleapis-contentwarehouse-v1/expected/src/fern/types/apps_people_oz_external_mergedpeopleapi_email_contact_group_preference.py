

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_email_contact_group_preference_type import (
    AppsPeopleOzExternalMergedpeopleapiEmailContactGroupPreferenceType,
)


class AppsPeopleOzExternalMergedpeopleapiEmailContactGroupPreference(UniversalBaseModel):
    """
    Preferred email addresses for contact groups.
    """

    contact_group_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contactGroupId"), pydantic.Field(alias="contactGroupId")
    ] = None
    is_synthetic: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSynthetic"),
        pydantic.Field(
            alias="isSynthetic",
            description="If the Preference was implicitly set by PeopleApi/Contacts Service. A preference with this bit will not be saved to storage. See go/contact-group-email-preference-papi-problem for more info.",
        ),
    ] = None
    """
    If the Preference was implicitly set by PeopleApi/Contacts Service. A preference with this bit will not be saved to storage. See go/contact-group-email-preference-papi-problem for more info.
    """

    type: typing.Optional[AppsPeopleOzExternalMergedpeopleapiEmailContactGroupPreferenceType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
