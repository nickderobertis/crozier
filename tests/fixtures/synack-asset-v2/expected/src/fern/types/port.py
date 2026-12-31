

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .port_number import PortNumber
from .port_observed_state import PortObservedState
from .port_protocol import PortProtocol
from .scope import Scope
from .updatable import Updatable


class Port(Updatable):
    number: typing.Optional[PortNumber] = None
    protocol: typing.Optional[PortProtocol] = None
    scope: Scope
    service: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of (expected) service running on port. Will use the [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) for well-known ports.
    """

    observed_state: typing_extensions.Annotated[
        PortObservedState, FieldMetadata(alias="observedState"), pydantic.Field(alias="observedState")
    ]
    detected_service: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="detectedService"),
        pydantic.Field(
            alias="detectedService", description="Name of detected service running on port according to fingerprinting."
        ),
    ] = None
    """
    Name of detected service running on port according to fingerprinting.
    """

    detected_product_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="detectedProductName"),
        pydantic.Field(
            alias="detectedProductName",
            description="Name of software product running on port according to fingerprinting.",
        ),
    ] = None
    """
    Name of software product running on port according to fingerprinting.
    """

    detected_product_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="detectedProductVersion"),
        pydantic.Field(
            alias="detectedProductVersion",
            description="Version of software product running on port according to fingerprinting.",
        ),
    ] = None
    """
    Version of software product running on port according to fingerprinting.
    """

    detected_product_confidence_level: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="detectedProductConfidenceLevel"),
        pydantic.Field(
            alias="detectedProductConfidenceLevel",
            description="Confidence level of detected product on port according to fingerprinting.",
        ),
    ] = None
    """
    Confidence level of detected product on port according to fingerprinting.
    """

    detected_product_cpe: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="detectedProductCPE"),
        pydantic.Field(alias="detectedProductCPE", description="CPE for detected product according to fingerprinting."),
    ] = None
    """
    CPE for detected product according to fingerprinting.
    """

    service_banner: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceBanner"),
        pydantic.Field(alias="serviceBanner", description="Port banner according to fingerprinting."),
    ] = None
    """
    Port banner according to fingerprinting.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
