

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_teams_extended_data_failures_item import (
    AppsPeopleOzExternalMergedpeopleapiTeamsExtendedDataFailuresItem,
)


class AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData(UniversalBaseModel):
    """
    *UNSUPPORTED*. This message is never populated and is no longer used.
    """

    admin_to: typing_extensions.Annotated[
        typing.Optional[typing.List["AppsPeopleOzExternalMergedpeopleapiPerson"]],
        FieldMetadata(alias="adminTo"),
        pydantic.Field(alias="adminTo"),
    ] = None
    admins: typing.Optional[typing.List["AppsPeopleOzExternalMergedpeopleapiPerson"]] = None
    dotted_line_managers: typing_extensions.Annotated[
        typing.Optional[typing.List["AppsPeopleOzExternalMergedpeopleapiPerson"]],
        FieldMetadata(alias="dottedLineManagers"),
        pydantic.Field(alias="dottedLineManagers"),
    ] = None
    dotted_line_reports: typing_extensions.Annotated[
        typing.Optional["AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber"],
        FieldMetadata(alias="dottedLineReports"),
        pydantic.Field(alias="dottedLineReports"),
    ] = None
    failures: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiTeamsExtendedDataFailuresItem]] = None
    management_chain: typing_extensions.Annotated[
        typing.Optional[typing.List["AppsPeopleOzExternalMergedpeopleapiPerson"]],
        FieldMetadata(alias="managementChain"),
        pydantic.Field(alias="managementChain"),
    ] = None
    reports: typing.Optional["AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .apps_people_oz_external_mergedpeopleapi_person import AppsPeopleOzExternalMergedpeopleapiPerson
from .apps_people_oz_external_mergedpeopleapi_person_list_with_total_number import (
    AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber,
)

update_forward_refs(
    AppsPeopleOzExternalMergedpeopleapiTeamsExtendedData,
    AppsPeopleOzExternalMergedpeopleapiPerson=AppsPeopleOzExternalMergedpeopleapiPerson,
    AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber=AppsPeopleOzExternalMergedpeopleapiPersonListWithTotalNumber,
)
