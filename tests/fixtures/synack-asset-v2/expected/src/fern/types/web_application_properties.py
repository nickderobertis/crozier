

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .application_asset import ApplicationAsset
from .htt_ping_settings import HttPingSettings
from .network_ref import NetworkRef
from .scan_state import ScanState


class WebApplicationProperties(ApplicationAsset, NetworkRef):
    url: str
    reachability_image_capture_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reachabilityImageCaptureUrl"),
        pydantic.Field(
            alias="reachabilityImageCaptureUrl",
            description="Optional URL to image capture of failed reachability check.",
        ),
    ] = None
    """
    Optional URL to image capture of failed reachability check.
    """

    mfa: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Optional MFA/OTP/CAPTCHA
    """

    self_registration: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="selfRegistration"),
        pydantic.Field(alias="selfRegistration", description="Optional self registration"),
    ] = None
    """
    Optional self registration
    """

    ntlm: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Optional new technology lan manager.
    """

    httping_settings: typing_extensions.Annotated[
        typing.Optional[HttPingSettings],
        FieldMetadata(alias="httpingSettings"),
        pydantic.Field(alias="httpingSettings"),
    ] = None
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

    scan_last_accepted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="scanLastAcceptedAt"),
        pydantic.Field(
            alias="scanLastAcceptedAt", description="The last date time the web application was accepted to scan."
        ),
    ] = None
    """
    The last date time the web application was accepted to scan.
    """

    last_successful_scan: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSuccessfulScan"),
        pydantic.Field(alias="lastSuccessfulScan", description="The last date time the asset scan was successful."),
    ] = None
    """
    The last date time the asset scan was successful.
    """

    last_fingerprint: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastFingerprint"),
        pydantic.Field(alias="lastFingerprint", description="Last time a fingerprinting scan checked the asset."),
    ] = None
    """
    Last time a fingerprinting scan checked the asset.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
