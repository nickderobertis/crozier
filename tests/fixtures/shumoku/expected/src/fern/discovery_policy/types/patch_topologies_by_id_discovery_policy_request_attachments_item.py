

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .patch_topologies_by_id_discovery_policy_request_attachments_item_access_protocol import (
    PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccessProtocol,
)
from .patch_topologies_by_id_discovery_policy_request_attachments_item_policy_mode import (
    PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicyMode,
)


class PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Access(UniversalBaseModel):
    kind: typing.Literal["access"] = "access"
    protocol: PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccessProtocol
    community: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Policy(UniversalBaseModel):
    kind: typing.Literal["policy"] = "policy"
    mode: typing.Optional[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicyMode] = None
    interval_ms: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="intervalMs"), pydantic.Field(alias="intervalMs")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem = typing_extensions.Annotated[
    typing.Union[
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Access,
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Policy,
    ],
    pydantic.Field(discriminator="kind"),
]
