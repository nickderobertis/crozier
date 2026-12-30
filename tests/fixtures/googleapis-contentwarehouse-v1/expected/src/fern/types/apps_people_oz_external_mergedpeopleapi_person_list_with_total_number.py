

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber(UniversalBaseModel):
    """
    A person list with total number specified.
    """

    people: typing.Optional[typing.List["AppsPeopleOzExternalMergedpeopleapiPerson"]] = None
    total_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalNumber"),
        pydantic.Field(
            alias="totalNumber",
            description="The total number of people, which is aways no less than the size of the above list.",
        ),
    ] = None
    """
    The total number of people, which is aways no less than the size of the above list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .apps_people_oz_external_mergedpeopleapi_person import AppsPeopleOzExternalMergedpeopleapiPerson
from .apps_people_oz_external_mergedpeopleapi_teams_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData,
)

update_forward_refs(
    AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber,
    AppsPeopleOzExternalMergedpeopleapiPerson=AppsPeopleOzExternalMergedpeopleapiPerson,
    AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData=AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData,
)
