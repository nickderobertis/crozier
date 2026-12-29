

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .federation_port import FederationPort
from .mission import Mission
from .v1tls import V1Tls


class FederationConfigInfo(UniversalBaseModel):
    server_port_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="serverPortEnabled"), pydantic.Field(alias="serverPortEnabled")
    ] = None
    server_portv1: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="serverPortv1"), pydantic.Field(alias="serverPortv1")
    ] = None
    server_portv2: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="serverPortv2"), pydantic.Field(alias="serverPortv2")
    ] = None
    server_port_enabledv2: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="serverPortEnabledv2"), pydantic.Field(alias="serverPortEnabledv2")
    ] = None
    truststore_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="truststorePath"), pydantic.Field(alias="truststorePath")
    ] = None
    truststore_pass: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="truststorePass"), pydantic.Field(alias="truststorePass")
    ] = None
    tls_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tlsVersion"), pydantic.Field(alias="tlsVersion")
    ] = None
    web_base_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="webBaseURL"), pydantic.Field(alias="webBaseURL")
    ] = None
    allow_mission_federation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowMissionFederation"),
        pydantic.Field(alias="allowMissionFederation"),
    ] = None
    allow_data_feed_federation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowDataFeedFederation"),
        pydantic.Field(alias="allowDataFeedFederation"),
    ] = None
    allow_federated_delete: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowFederatedDelete"), pydantic.Field(alias="allowFederatedDelete")
    ] = None
    enable_mission_federation_disruption_tolerance: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableMissionFederationDisruptionTolerance"),
        pydantic.Field(alias="enableMissionFederationDisruptionTolerance"),
    ] = None
    mission_federation_disruption_tolerance_recency_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="missionFederationDisruptionToleranceRecencySeconds"),
        pydantic.Field(alias="missionFederationDisruptionToleranceRecencySeconds"),
    ] = None
    mission_interval: typing_extensions.Annotated[
        typing.Optional[typing.List[Mission]],
        FieldMetadata(alias="missionInterval"),
        pydantic.Field(alias="missionInterval"),
    ] = None
    core_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="coreVersion"), pydantic.Field(alias="coreVersion")
    ] = None
    v1ports: typing_extensions.Annotated[
        typing.Optional[typing.List[FederationPort]], FieldMetadata(alias="v1Ports"), pydantic.Field(alias="v1Ports")
    ] = None
    v1tls: typing_extensions.Annotated[
        typing.Optional[typing.List[V1Tls]], FieldMetadata(alias="v1Tls"), pydantic.Field(alias="v1Tls")
    ] = None
    enable_data_package_and_mission_file_filter: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableDataPackageAndMissionFileFilter"),
        pydantic.Field(alias="enableDataPackageAndMissionFileFilter"),
    ] = None
    file_extension: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="fileExtension"), pydantic.Field(alias="fileExtension")
    ] = None
    enabled: typing.Optional[bool] = None
    enable_mission_federation_file_filter: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableMissionFederationFileFilter"),
        pydantic.Field(alias="enableMissionFederationFileFilter"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(FederationConfigInfo)
