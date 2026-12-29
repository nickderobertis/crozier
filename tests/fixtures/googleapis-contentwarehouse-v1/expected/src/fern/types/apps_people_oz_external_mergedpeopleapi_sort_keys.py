

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_affinity import AppsPeopleOzExternalMergedpeopleapiAffinity


class AppsPeopleOzExternalMergedpeopleapiSortKeys(UniversalBaseModel):
    affinity: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiAffinity]] = None
    interaction_rank: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="interactionRank"),
        pydantic.Field(
            alias="interactionRank",
            description="Deprecated. This field is only populated with 0.000 for legacy reasons. Clients should not use this field.",
        ),
    ] = None
    """
    Deprecated. This field is only populated with 0.000 for legacy reasons. Clients should not use this field.
    """

    last_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName")
    ] = None
    last_name_raw: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastNameRaw"), pydantic.Field(alias="lastNameRaw")
    ] = None
    name: typing.Optional[str] = None
    name_raw: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nameRaw"),
        pydantic.Field(
            alias="nameRaw",
            description="Raw name strings that were used to generate the name and last_name sort keys fields above. Contacts+ need them to generate section headers for list view (b/30642866).",
        ),
    ] = None
    """
    Raw name strings that were used to generate the name and last_name sort keys fields above. Contacts+ need them to generate section headers for list view (b/30642866).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
