

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .array_of_ip_ranges import ArrayOfIpRanges
from .cloud_platform import CloudPlatform
from .network_ref import NetworkRef
from .operating_system import OperatingSystem
from .port import Port
from .scan_state import ScanState


class HostProperties(NetworkRef):
    ip_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ipAddress"),
        pydantic.Field(alias="ipAddress", description="IP v4 or v6 address."),
    ] = None
    """
    IP v4 or v6 address.
    """

    cidr: typing.Optional[str] = pydantic.Field(default=None)
    """
    IP v4 or v6 CIDR notation.
    """

    ip_ranges: typing_extensions.Annotated[
        typing.Optional[ArrayOfIpRanges],
        FieldMetadata(alias="ipRanges"),
        pydantic.Field(alias="ipRanges", description="List of CIDRs and IP Ranges"),
    ] = None
    """
    List of CIDRs and IP Ranges
    """

    first_ip_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstIPAddress"),
        pydantic.Field(alias="firstIPAddress", description="The first IP address in the range (CIDRs only)."),
    ] = None
    """
    The first IP address in the range (CIDRs only).
    """

    last_ip_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastIPAddress"),
        pydantic.Field(alias="lastIPAddress", description="The last IP address in the range (CIDRs only)."),
    ] = None
    """
    The last IP address in the range (CIDRs only).
    """

    fqdn: typing.Optional[str] = pydantic.Field(default=None)
    """
    Fully-qualified domain name.
    """

    hostname: typing.Optional[str] = pydantic.Field(default=None)
    """
    Host name.
    """

    autonomous_system_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="autonomousSystemNumber"),
        pydantic.Field(
            alias="autonomousSystemNumber",
            description="Autonomous System Number in asdot notation. See https://datatracker.ietf.org/doc/rfc5396/.",
        ),
    ] = None
    """
    Autonomous System Number in asdot notation. See https://datatracker.ietf.org/doc/rfc5396/.
    """

    autonomous_system_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="autonomousSystemName"),
        pydantic.Field(
            alias="autonomousSystemName",
            description="Name of Autonomous System. See https://datatracker.ietf.org/doc/rfc5396/.",
        ),
    ] = None
    """
    Name of Autonomous System. See https://datatracker.ietf.org/doc/rfc5396/.
    """

    cloud_instance_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cloudInstanceName"),
        pydantic.Field(alias="cloudInstanceName", description="Name of instance when cloudPlatform is provided."),
    ] = None
    """
    Name of instance when cloudPlatform is provided.
    """

    cloud_platform: typing_extensions.Annotated[
        typing.Optional[CloudPlatform], FieldMetadata(alias="cloudPlatform"), pydantic.Field(alias="cloudPlatform")
    ] = None
    operating_system: typing_extensions.Annotated[
        typing.Optional[OperatingSystem],
        FieldMetadata(alias="operatingSystem"),
        pydantic.Field(alias="operatingSystem"),
    ] = None
    provider_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerName"),
        pydantic.Field(
            alias="providerName", description="Name of the cloud or hosting provider according to fingerprinting."
        ),
    ] = None
    """
    Name of the cloud or hosting provider according to fingerprinting.
    """

    latitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    Latitude of geolocated asset according to fingerprinting.
    """

    longitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    Longitude of geolocated asset according to fingerprinting.
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    City of geolocated asset according to fingerprinting.
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Country of geolocated asset according to fingerprinting.
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    State of geolocated asset according to fingerprinting.
    """

    ports: typing.Optional[typing.List[Port]] = pydantic.Field(default=None)
    """
    Ports of a single host.
    """

    ports_open_total: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="portsOpenTotal"),
        pydantic.Field(
            alias="portsOpenTotal",
            description="The number of open ports (TCP or UDP) for a single IP address host asset.",
        ),
    ] = None
    """
    The number of open ports (TCP or UDP) for a single IP address host asset.
    """

    rdns_hostnames: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rdnsHostnames"),
        pydantic.Field(alias="rdnsHostnames", description="Hostnames returned by reverse DNS part of fingerprinting."),
    ] = None
    """
    Hostnames returned by reverse DNS part of fingerprinting.
    """

    last_fingerprint: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastFingerprint"),
        pydantic.Field(alias="lastFingerprint", description="Last time a fingerprinting scan checked the asset."),
    ] = None
    """
    Last time a fingerprinting scan checked the asset.
    """

    last_successful_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSuccessfulScan"),
        pydantic.Field(alias="lastSuccessfulScan", description="The last date time the asset scan was successful."),
    ] = None
    """
    The last date time the asset scan was successful.
    """

    last_failed_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastFailedScan"),
        pydantic.Field(alias="lastFailedScan", description="The last date time the asset scan was failed."),
    ] = None
    """
    The last date time the asset scan was failed.
    """

    times_finished: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="timesFinished"),
        pydantic.Field(alias="timesFinished", description="Number of times web application scan finished."),
    ] = None
    """
    Number of times web application scan finished.
    """

    times_failed: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="timesFailed"),
        pydantic.Field(alias="timesFailed", description="Number of times web application scan failed."),
    ] = None
    """
    Number of times web application scan failed.
    """

    times_last_failed: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="timesLastFailed"),
        pydantic.Field(
            alias="timesLastFailed",
            description="Number of times web application scan failed since the last finished scan.",
        ),
    ] = None
    """
    Number of times web application scan failed since the last finished scan.
    """

    scan_state: typing_extensions.Annotated[
        typing.Optional[ScanState], FieldMetadata(alias="scanState"), pydantic.Field(alias="scanState")
    ] = None
    scan_state_updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="scanStateUpdatedAt"),
        pydantic.Field(alias="scanStateUpdatedAt", description="The date time the scan state was updated."),
    ] = None
    """
    The date time the scan state was updated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
