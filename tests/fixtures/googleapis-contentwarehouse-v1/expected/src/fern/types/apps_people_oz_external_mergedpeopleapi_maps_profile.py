

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_maps_profile_field_restriction import (
    AppsPeopleOzExternalMergedpeopleapiMapsProfileFieldRestriction,
)
from .apps_people_oz_external_mergedpeopleapi_maps_profile_url_link import (
    AppsPeopleOzExternalMergedpeopleapiMapsProfileUrlLink,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiMapsProfile(UniversalBaseModel):
    """
    Maps Profile Data. See go/product-profiles-backend-api.
    """

    field_restriction: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiMapsProfileFieldRestriction]],
        FieldMetadata(alias="fieldRestriction"),
        pydantic.Field(alias="fieldRestriction"),
    ] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    tagline: typing.Optional[str] = None
    website_link: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiMapsProfileUrlLink],
        FieldMetadata(alias="websiteLink"),
        pydantic.Field(
            alias="websiteLink", description="A link to the profile owner's website to be displayed in profile."
        ),
    ] = None
    """
    A link to the profile owner's website to be displayed in profile.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
