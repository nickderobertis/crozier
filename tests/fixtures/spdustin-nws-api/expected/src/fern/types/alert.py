

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .alert_category import AlertCategory
from .alert_certainty import AlertCertainty
from .alert_geocode import AlertGeocode
from .alert_id import AlertId
from .alert_message_type import AlertMessageType
from .alert_references_item import AlertReferencesItem
from .alert_response import AlertResponse
from .alert_severity import AlertSeverity
from .alert_status import AlertStatus
from .alert_urgency import AlertUrgency


class Alert(UniversalBaseModel):
    """
    An object representing a public alert message. Unless otherwise noted, the fields in this object correspond to the National Weather Service CAP v1.2 specification, which extends the OASIS Common Alerting Protocol (CAP) v1.2 specification and USA Integrated Public Alert and Warning System (IPAWS) Profile v1.0. Refer to this documentation for more complete information. http://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html http://docs.oasis-open.org/emergency/cap/v1.2/ipaws-profile/v1.0/cs01/cap-v1.2-ipaws-profile-cs01.html https://alerts.weather.gov/#technical-notes-v12
    """

    id: typing.Optional[AlertId] = None
    area_desc: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="areaDesc"),
        pydantic.Field(alias="areaDesc", description="A textual description of the area affected by the alert."),
    ] = None
    """
    A textual description of the area affected by the alert.
    """

    geocode: typing.Optional[AlertGeocode] = pydantic.Field(default=None)
    """
    Lists of codes for NWS public zones and counties affected by the alert.
    """

    affected_zones: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="affectedZones"),
        pydantic.Field(
            alias="affectedZones",
            description="An array of API links for zones affected by the alert. This is an API-specific extension field and is not part of the CAP specification.",
        ),
    ] = None
    """
    An array of API links for zones affected by the alert. This is an API-specific extension field and is not part of the CAP specification.
    """

    references: typing.Optional[typing.List[AlertReferencesItem]] = pydantic.Field(default=None)
    """
    A list of prior alerts that this alert updates or replaces.
    """

    sent: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time of the origination of the alert message.
    """

    effective: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The effective time of the information of the alert message.
    """

    onset: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The expected time of the beginning of the subject event of the alert message.
    """

    expires: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The expiry time of the information of the alert message.
    """

    ends: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The expected end time of the subject event of the alert message.
    """

    status: typing.Optional[AlertStatus] = None
    message_type: typing_extensions.Annotated[
        typing.Optional[AlertMessageType], FieldMetadata(alias="messageType"), pydantic.Field(alias="messageType")
    ] = None
    category: typing.Optional[AlertCategory] = pydantic.Field(default=None)
    """
    The code denoting the category of the subject event of the alert message.
    """

    severity: typing.Optional[AlertSeverity] = None
    certainty: typing.Optional[AlertCertainty] = None
    urgency: typing.Optional[AlertUrgency] = None
    event: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text denoting the type of the subject event of the alert message.
    """

    sender: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email address of the NWS webmaster.
    """

    sender_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="senderName"),
        pydantic.Field(alias="senderName", description="The text naming the originator of the alert message."),
    ] = None
    """
    The text naming the originator of the alert message.
    """

    headline: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text headline of the alert message.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text describing the subject event of the alert message.
    """

    instruction: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text describing the recommended action to be taken by recipients of the alert message.
    """

    response: typing.Optional[AlertResponse] = pydantic.Field(default=None)
    """
    The code denoting the type of action recommended for the target audience. This corresponds to responseType in the CAP specification.
    """

    parameters: typing.Optional[typing.Dict[str, typing.List[typing.Any]]] = pydantic.Field(default=None)
    """
    System-specific additional parameters associated with the alert message. The keys in this object correspond to parameter definitions in the NWS CAP specification.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
