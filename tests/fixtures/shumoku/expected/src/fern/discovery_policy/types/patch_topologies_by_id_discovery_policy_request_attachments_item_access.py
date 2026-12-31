

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .patch_topologies_by_id_discovery_policy_request_attachments_item_access_protocol import (
    PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccessProtocol,
)


class PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccess(UniversalBaseModel):
    protocol: PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccessProtocol
    community: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
