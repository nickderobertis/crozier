

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_maps_profile_field_restriction_type import (
    AppsPeopleOzExternalMergedpeopleapiMapsProfileFieldRestrictionType,
)


class AppsPeopleOzExternalMergedpeopleapiMapsProfileFieldRestriction(UniversalBaseModel):
    client_data: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientData"),
        pydantic.Field(
            alias="clientData", description="Opaque data associated with this restriction e.g. abuse status."
        ),
    ] = None
    """
    Opaque data associated with this restriction e.g. abuse status.
    """

    type: typing.Optional[AppsPeopleOzExternalMergedpeopleapiMapsProfileFieldRestrictionType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
