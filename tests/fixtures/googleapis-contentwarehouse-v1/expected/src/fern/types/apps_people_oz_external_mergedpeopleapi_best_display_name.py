

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_best_display_name_container_type import (
    AppsPeopleOzExternalMergedpeopleapiBestDisplayNameContainerType,
)


class AppsPeopleOzExternalMergedpeopleapiBestDisplayName(UniversalBaseModel):
    """
    The best suggested name to use for the Person from the available source fields, which may include FileAs, Name, Org, Email, IM, Phone, ... Rough source container priority order is Contact, then Profile, then Place.
    """

    container_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiBestDisplayNameContainerType],
        FieldMetadata(alias="containerType"),
        pydantic.Field(alias="containerType", description="The container the suggested name was sourced from"),
    ] = None
    """
    The container the suggested name was sourced from
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description="The display name. This name is intended to be the best name to display for this Person. It may be built from a variety of fields, even if those fields are not explicitly requested in the request mask. Generally, the display name is formatted in 'first last' format. If the name appears to be a CJK name (as determined by a heuristic), the 'last first' format will be used. There may be other cases that the 'last first' format is used which are not documented here. See the code at: http://google3/java/com/google/focus/backend/client/DisplayNameFormatter.java?l=659&rcl=351360938",
        ),
    ] = None
    """
    The display name. This name is intended to be the best name to display for this Person. It may be built from a variety of fields, even if those fields are not explicitly requested in the request mask. Generally, the display name is formatted in 'first last' format. If the name appears to be a CJK name (as determined by a heuristic), the 'last first' format will be used. There may be other cases that the 'last first' format is used which are not documented here. See the code at: http://google3/java/com/google/focus/backend/client/DisplayNameFormatter.java?l=659&rcl=351360938
    """

    display_name_last_first: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayNameLastFirst"),
        pydantic.Field(
            alias="displayNameLastFirst",
            description="The display name, always in 'last first' format. This field does not depend on the format of `display_name` and will always be in 'last first' format.",
        ),
    ] = None
    """
    The display name, always in 'last first' format. This field does not depend on the format of `display_name` and will always be in 'last first' format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
