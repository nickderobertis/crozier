

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .put_manifest_payload_deployed_to_item_destination_organization_type import (
    PutManifestPayloadDeployedToItemDestinationOrganizationType,
)


class PutManifestPayloadDeployedToItem(UniversalBaseModel):
    destination_organization_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the organization that the manifest was deployed to
    """

    destination_manifest_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the manifest that was deployed to
    """

    destination_organization_type: typing.Optional[PutManifestPayloadDeployedToItemDestinationOrganizationType] = None
    last_triggered_at: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
