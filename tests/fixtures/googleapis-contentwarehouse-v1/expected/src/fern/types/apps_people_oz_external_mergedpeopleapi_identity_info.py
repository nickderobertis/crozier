

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_source_identity import AppsPeopleOzExternalMergedpeopleapiSourceIdentity


class AppsPeopleOzExternalMergedpeopleapiIdentityInfo(UniversalBaseModel):
    original_lookup_token: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="originalLookupToken"),
        pydantic.Field(
            alias="originalLookupToken",
            description="Original lookup token from the request that resulted in this person or one of its containers.",
        ),
    ] = None
    """
    Original lookup token from the request that resulted in this person or one of its containers.
    """

    previous_person_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="previousPersonId"),
        pydantic.Field(
            alias="previousPersonId",
            description="Any former IDs this person may have had, in the case that their ID may have changed. Populated only for sync requests. Examples of such changes include adding an edge to a contact that links to a profile. The ID will change from being contact-oriented to being profile-oriented. To be used to clear out old versions of a person.",
        ),
    ] = None
    """
    Any former IDs this person may have had, in the case that their ID may have changed. Populated only for sync requests. Examples of such changes include adding an edge to a contact that links to a profile. The ID will change from being contact-oriented to being profile-oriented. To be used to clear out old versions of a person.
    """

    source_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiSourceIdentity]],
        FieldMetadata(alias="sourceIds"),
        pydantic.Field(
            alias="sourceIds",
            description="A list of sources contributing to the merged person, including profiles (with gaia-id), contacts and synthetic-contacts.",
        ),
    ] = None
    """
    A list of sources contributing to the merged person, including profiles (with gaia-id), contacts and synthetic-contacts.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
