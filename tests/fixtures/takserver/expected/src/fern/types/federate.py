

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .mission import Mission
from .outbound_group_hop_limit import OutboundGroupHopLimit


class Federate(UniversalBaseModel):
    inbound_group_mapping: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="inboundGroupMapping"),
        pydantic.Field(alias="inboundGroupMapping"),
    ] = None
    inbound_group: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="inboundGroup"), pydantic.Field(alias="inboundGroup")
    ] = None
    outbound_group: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="outboundGroup"), pydantic.Field(alias="outboundGroup")
    ] = None
    mission_federate_default: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="missionFederateDefault"),
        pydantic.Field(alias="missionFederateDefault"),
    ] = None
    mission: typing.Optional[typing.List[Mission]] = None
    outbound_group_hop_limit: typing_extensions.Annotated[
        typing.Optional[typing.List[OutboundGroupHopLimit]],
        FieldMetadata(alias="outboundGroupHopLimit"),
        pydantic.Field(alias="outboundGroupHopLimit"),
    ] = None
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    notes: typing.Optional[str] = None
    share_alerts: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="shareAlerts"), pydantic.Field(alias="shareAlerts")
    ] = None
    archive: typing.Optional[bool] = None
    federated_group_mapping: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="federatedGroupMapping"),
        pydantic.Field(alias="federatedGroupMapping"),
    ] = None
    automatic_group_mapping: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="automaticGroupMapping"),
        pydantic.Field(alias="automaticGroupMapping"),
    ] = None
    max_hops: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxHops"), pydantic.Field(alias="maxHops")
    ] = None
    use_group_hop_limiting: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="useGroupHopLimiting"), pydantic.Field(alias="useGroupHopLimiting")
    ] = None
    fallback_when_no_group_mappings: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fallbackWhenNoGroupMappings"),
        pydantic.Field(alias="fallbackWhenNoGroupMappings"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Federate)
