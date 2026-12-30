

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiRelationRelationDetails(UniversalBaseModel):
    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Equivalent to Name.display_name for the person_id profile."),
    ] = None
    """
    Equivalent to Name.display_name for the person_id profile.
    """

    job_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jobTitle"),
        pydantic.Field(
            alias="jobTitle",
            description="Equivalent to Organization.title for the primary organization of the person_id profile.",
        ),
    ] = None
    """
    Equivalent to Organization.title for the primary organization of the person_id profile.
    """

    person_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="personId"), pydantic.Field(alias="personId")
    ] = None
    photo_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="photoUrl"),
        pydantic.Field(alias="photoUrl", description="Equivalent to Photo.url for the person_id profile."),
    ] = None
    """
    Equivalent to Photo.url for the person_id profile.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
