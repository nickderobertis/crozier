

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .date import Date
from .enterprise_topaz_frontend_teams_link import EnterpriseTopazFrontendTeamsLink
from .enterprise_topaz_frontend_teams_person_core_phone_number import EnterpriseTopazFrontendTeamsPersonCorePhoneNumber
from .map_info import MapInfo
from .person_core_availability_status import PersonCoreAvailabilityStatus
from .safe_url_proto import SafeUrlProto


class PersonCore(UniversalBaseModel):
    """
    Information for rendering a person. NEXT ID: 37
    """

    address_me_as: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="addressMeAs"),
        pydantic.Field(
            alias="addressMeAs",
            description="Instructions for how to address this person (e.g. custom pronouns). For google.com this is a set of pronouns from a defined list of options.",
        ),
    ] = None
    """
    Instructions for how to address this person (e.g. custom pronouns). For google.com this is a set of pronouns from a defined list of options.
    """

    admin_to: typing_extensions.Annotated[
        typing.Optional[typing.List["PersonCore"]],
        FieldMetadata(alias="adminTo"),
        pydantic.Field(
            alias="adminTo",
            description="People the profile owner is an admin to. Note that not all fields of these PersonCores will be set, in particular, relationships will be empty.",
        ),
    ] = None
    """
    People the profile owner is an admin to. Note that not all fields of these PersonCores will be set, in particular, relationships will be empty.
    """

    admins: typing.Optional[typing.List["PersonCore"]] = pydantic.Field(default=None)
    """
    The profile owner's admins in no particular order. Note that not all fields of these PersonCores will be set, in particular, relationships will be empty.
    """

    availability_status: typing_extensions.Annotated[
        typing.Optional[PersonCoreAvailabilityStatus],
        FieldMetadata(alias="availabilityStatus"),
        pydantic.Field(alias="availabilityStatus"),
    ] = None
    birthday: typing.Optional[Date] = pydantic.Field(default=None)
    """
    Person birthday.
    """

    calendar_url: typing_extensions.Annotated[
        typing.Optional[SafeUrlProto],
        FieldMetadata(alias="calendarUrl"),
        pydantic.Field(alias="calendarUrl", description="The URL to open the profile owner's primary calendar."),
    ] = None
    """
    The URL to open the profile owner's primary calendar.
    """

    chat_url: typing_extensions.Annotated[
        typing.Optional[SafeUrlProto],
        FieldMetadata(alias="chatUrl"),
        pydantic.Field(
            alias="chatUrl",
            description="The URL to start a chat conversation with the profile owner. For google.com this is a Hangouts URL.",
        ),
    ] = None
    """
    The URL to start a chat conversation with the profile owner. For google.com this is a Hangouts URL.
    """

    cost_center: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="costCenter"),
        pydantic.Field(alias="costCenter", description='Person\'s cost center as a string, e.g. "926: Googler Apps".'),
    ] = None
    """
    Person's cost center as a string, e.g. "926: Googler Apps".
    """

    department: typing.Optional[str] = pydantic.Field(default=None)
    """
    The person's Organization department, e.g. "People Operations". For google.com this is usually called "area".
    """

    direct_reports: typing_extensions.Annotated[
        typing.Optional[typing.List["PersonCore"]],
        FieldMetadata(alias="directReports"),
        pydantic.Field(
            alias="directReports",
            description="A subset of the profile owner's direct reports. The number of entities here may be less than total_direct_reports_count, because typically ProfileResponse does not include all the person's reports, if there are too many to retrieve efficiently. Note that not all fields of these PersonCores will be set, in particular, relationships will be empty.",
        ),
    ] = None
    """
    A subset of the profile owner's direct reports. The number of entities here may be less than total_direct_reports_count, because typically ProfileResponse does not include all the person's reports, if there are too many to retrieve efficiently. Note that not all fields of these PersonCores will be set, in particular, relationships will be empty.
    """

    dotted_line_managers: typing_extensions.Annotated[
        typing.Optional[typing.List["PersonCore"]],
        FieldMetadata(alias="dottedLineManagers"),
        pydantic.Field(
            alias="dottedLineManagers",
            description="The profile owner's direct dotted line managers in no particular order. Note that not all fields of these PersonCores will be set, in particular, relationships will be empty.",
        ),
    ] = None
    """
    The profile owner's direct dotted line managers in no particular order. Note that not all fields of these PersonCores will be set, in particular, relationships will be empty.
    """

    dotted_line_reports: typing_extensions.Annotated[
        typing.Optional[typing.List["PersonCore"]],
        FieldMetadata(alias="dottedLineReports"),
        pydantic.Field(
            alias="dottedLineReports",
            description="A subset of the profile owner's dotted-line reports. The number of entities here may be less than total_dlr_count. Note that not all fields of these PersonCores will be set, in particular, relationships will be empty.",
        ),
    ] = None
    """
    A subset of the profile owner's dotted-line reports. The number of entities here may be less than total_dlr_count. Note that not all fields of these PersonCores will be set, in particular, relationships will be empty.
    """

    emails: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    E-mail addresses of the person. The primary or preferred email should be first.
    """

    employee_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="employeeId"),
        pydantic.Field(
            alias="employeeId",
            description='Person\'s employee number (external ID of type "organization") For google.com this is the badge number (e.g. 2 for Larry Page).',
        ),
    ] = None
    """
    Person's employee number (external ID of type "organization") For google.com this is the badge number (e.g. 2 for Larry Page).
    """

    fingerprint: typing.Optional[str] = pydantic.Field(default=None)
    """
    A fingerprint used by PAPI to reliably determine if a resource has changed Externally it is used as part of the etag.
    """

    fte_permille: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ftePermille"),
        pydantic.Field(
            alias="ftePermille", description="Full-time equivalent (in ‰) (e.g. 800 for a person who's working 80%)."
        ),
    ] = None
    """
    Full-time equivalent (in ‰) (e.g. 800 for a person who's working 80%).
    """

    geo_location: typing_extensions.Annotated[
        typing.Optional[MapInfo], FieldMetadata(alias="geoLocation"), pydantic.Field(alias="geoLocation")
    ] = None
    gmail_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gmailUrl"), pydantic.Field(alias="gmailUrl")
    ] = None
    job_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jobTitle"),
        pydantic.Field(
            alias="jobTitle",
            description='Profile owner\'s job title (e.g. "Software Engineer"). For google.com this is the Workday preferred job title.',
        ),
    ] = None
    """
    Profile owner's job title (e.g. "Software Engineer"). For google.com this is the Workday preferred job title.
    """

    keyword_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="keywordTypes"),
        pydantic.Field(alias="keywordTypes", description="List of keys to use from the map 'keywords'."),
    ] = None
    """
    List of keys to use from the map 'keywords'.
    """

    keywords: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Custom keywords the domain admin has added.
    """

    links: typing.Optional[typing.List[EnterpriseTopazFrontendTeamsLink]] = pydantic.Field(default=None)
    """
    Custom links the profile owner has added.
    """

    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    Detailed desk location within the company. For google.com this is the desk location code (e.g. "DE-MUC-ARP-6T2-6T2C0C") if the person has a desk.
    """

    managers: typing.Optional[typing.List["PersonCore"]] = pydantic.Field(default=None)
    """
    The profile owner's management chain from top to bottom, where managers[0] is the CEO, manager[N-2] is the person's manager's manager and managers[N-1] is the person's direct manager. Note that not all fields of these PersonCores will be set, in particular, relationships will be empty.
    """

    mission: typing.Optional[str] = pydantic.Field(default=None)
    """
    Custom mission statement the profile owner has added.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable Unicode display name.
    """

    office_location: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="officeLocation"),
        pydantic.Field(
            alias="officeLocation",
            description='Office/building identifier within the company. For google.com this is the office code (e.g. "DE-MUC-ARP").',
        ),
    ] = None
    """
    Office/building identifier within the company. For google.com this is the office code (e.g. "DE-MUC-ARP").
    """

    person_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="personId"),
        pydantic.Field(alias="personId", description="The person's obfuscated Gaia ID."),
    ] = None
    """
    The person's obfuscated Gaia ID.
    """

    phone_numbers: typing_extensions.Annotated[
        typing.Optional[typing.List[EnterpriseTopazFrontendTeamsPersonCorePhoneNumber]],
        FieldMetadata(alias="phoneNumbers"),
        pydantic.Field(alias="phoneNumbers"),
    ] = None
    photo_url: typing_extensions.Annotated[
        typing.Optional[SafeUrlProto],
        FieldMetadata(alias="photoUrl"),
        pydantic.Field(alias="photoUrl", description="Person photo."),
    ] = None
    """
    Person photo.
    """

    postal_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="postalAddress"),
        pydantic.Field(alias="postalAddress", description="Postal address of office/building."),
    ] = None
    """
    Postal address of office/building.
    """

    total_direct_reports_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalDirectReportsCount"),
        pydantic.Field(
            alias="totalDirectReportsCount", description="Total count of the profile owner's direct reports."
        ),
    ] = None
    """
    Total count of the profile owner's direct reports.
    """

    total_dlr_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalDlrCount"),
        pydantic.Field(alias="totalDlrCount", description="Total count of the profile owner's dotted-line reports."),
    ] = None
    """
    Total count of the profile owner's dotted-line reports.
    """

    total_fte_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="totalFteCount"),
        pydantic.Field(
            alias="totalFteCount",
            description="The sum of all profile owner's reports and their own full-time-equivalents in ‰ (e.g. 1800 if one report is working 80% and profile owner 100%).",
        ),
    ] = None
    """
    The sum of all profile owner's reports and their own full-time-equivalents in ‰ (e.g. 1800 if one report is working 80% and profile owner 100%).
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    External ID of type "login_id" for the profile. For google.com this is the username/LDAP.
    """

    waldo_come_back_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="waldoComeBackTime"), pydantic.Field(alias="waldoComeBackTime")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(PersonCore)
