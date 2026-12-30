

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_organization_assignment import (
    AppsPeopleOzExternalMergedpeopleapiOrganizationAssignment,
)
from .apps_people_oz_external_mergedpeopleapi_organization_project import (
    AppsPeopleOzExternalMergedpeopleapiOrganizationProject,
)
from .apps_people_oz_external_mergedpeopleapi_organization_type import (
    AppsPeopleOzExternalMergedpeopleapiOrganizationType,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .google_type_date import GoogleTypeDate


class AppsPeopleOzExternalMergedpeopleapiOrganization(UniversalBaseModel):
    assignment: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiOrganizationAssignment]] = None
    certification: typing.Optional[str] = None
    cost_center: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="costCenter"), pydantic.Field(alias="costCenter")
    ] = None
    current: typing.Optional[bool] = None
    department: typing.Optional[str] = None
    description: typing.Optional[str] = None
    domain: typing.Optional[str] = None
    end_calendar_day: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDate],
        FieldMetadata(alias="endCalendarDay"),
        pydantic.Field(
            alias="endCalendarDay",
            description="Start and End Dates are better represented as calendar entities. The intention is to replace timestamps. Not set if no value exists. Clients can choose whether to use has* semantics or default value semantics. For writes, the default proto and an absent message are equivalent. Legacy callers in the legacy_timestamp_event_write_behavior_enabled capability allowlist should write to PeopleApi via end_ms and migrate to setting both so they can be removed from the whitelist.",
        ),
    ] = None
    """
    Start and End Dates are better represented as calendar entities. The intention is to replace timestamps. Not set if no value exists. Clients can choose whether to use has* semantics or default value semantics. For writes, the default proto and an absent message are equivalent. Legacy callers in the legacy_timestamp_event_write_behavior_enabled capability allowlist should write to PeopleApi via end_ms and migrate to setting both so they can be removed from the whitelist.
    """

    end_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endMs"),
        pydantic.Field(
            alias="endMs",
            description="Clients are encouraged to read the end_calendar_day instead. PeopleApi writes will still use end_ms for legacy callers that are in the legacy_timestamp_event_write_behavior_enabled capability allowlist. New writers must use the calendar_day fields.",
        ),
    ] = None
    """
    Clients are encouraged to read the end_calendar_day instead. PeopleApi writes will still use end_ms for legacy callers that are in the legacy_timestamp_event_write_behavior_enabled capability allowlist. New writers must use the calendar_day fields.
    """

    end_ms_as_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endMsAsNumber"), pydantic.Field(alias="endMsAsNumber")
    ] = None
    formatted_string_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formattedStringType"),
        pydantic.Field(
            alias="formattedStringType",
            description="The `string_type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.",
        ),
    ] = None
    """
    The `string_type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.
    """

    fte_milli_percent: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="fteMilliPercent"), pydantic.Field(alias="fteMilliPercent")
    ] = None
    importance: typing.Optional[float] = None
    location: typing.Optional[str] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    name: typing.Optional[str] = None
    project: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiOrganizationProject]] = None
    start_calendar_day: typing_extensions.Annotated[
        typing.Optional[GoogleTypeDate],
        FieldMetadata(alias="startCalendarDay"),
        pydantic.Field(
            alias="startCalendarDay",
            description="Start and End Dates are better represented as calendar entities. The intention is to replace timestamps. Not set if no value exists. Clients can choose whether to use has* semantics or default value semantics. For writes, the default proto and an absent message are equivalent. Legacy callers in the legacy_timestamp_event_write_behavior_enabled capability allowlist should write to PeopleApi via start_ms and migrate to setting both so they can be removed from the allowlist.",
        ),
    ] = None
    """
    Start and End Dates are better represented as calendar entities. The intention is to replace timestamps. Not set if no value exists. Clients can choose whether to use has* semantics or default value semantics. For writes, the default proto and an absent message are equivalent. Legacy callers in the legacy_timestamp_event_write_behavior_enabled capability allowlist should write to PeopleApi via start_ms and migrate to setting both so they can be removed from the allowlist.
    """

    start_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startMs"),
        pydantic.Field(
            alias="startMs",
            description="Clients are encouraged to read the start_calendar_day instead. PeopleApi writes will still use start_ms for legacy callers that are in the legacy_timestamp_event_write_behavior_enabled capability allowlist. New writers must use the calendar_day fields.",
        ),
    ] = None
    """
    Clients are encouraged to read the start_calendar_day instead. PeopleApi writes will still use start_ms for legacy callers that are in the legacy_timestamp_event_write_behavior_enabled capability allowlist. New writers must use the calendar_day fields.
    """

    start_ms_as_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="startMsAsNumber"), pydantic.Field(alias="startMsAsNumber")
    ] = None
    string_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringType"),
        pydantic.Field(
            alias="stringType",
            description="The type of the organization. The type can be free form or one of these predefined values: * `work` * `school`",
        ),
    ] = None
    """
    The type of the organization. The type can be free form or one of these predefined values: * `work` * `school`
    """

    symbol: typing.Optional[str] = None
    title: typing.Optional[str] = None
    type: typing.Optional[AppsPeopleOzExternalMergedpeopleapiOrganizationType] = None
    yomi_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="yomiName"), pydantic.Field(alias="yomiName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
