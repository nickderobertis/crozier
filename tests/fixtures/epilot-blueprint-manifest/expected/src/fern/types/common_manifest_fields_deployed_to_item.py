

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .common_manifest_fields_deployed_to_item_destination_organization_type import (
    CommonManifestFieldsDeployedToItemDestinationOrganizationType,
)


class CommonManifestFieldsDeployedToItem(UniversalBaseModel):
    destination_organization_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the organization that the manifest was deployed to
    """

    destination_manifest_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the manifest that was deployed to
    """

    destination_organization_type: typing.Optional[CommonManifestFieldsDeployedToItemDestinationOrganizationType] = None
    last_triggered_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the deployment was last triggered
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
