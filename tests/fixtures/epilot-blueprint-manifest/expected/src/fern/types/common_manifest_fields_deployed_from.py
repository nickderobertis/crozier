

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .common_manifest_fields_deployed_from_source_organization_type import (
    CommonManifestFieldsDeployedFromSourceOrganizationType,
)


class CommonManifestFieldsDeployedFrom(UniversalBaseModel):
    """
    Information about the manifest that was deployed from, used to update existing deployments instead of always creating new ones
    """

    source_organization_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the organization that deployed the manifest
    """

    source_manifest_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the manifest that was deployed
    """

    source_organization_type: typing.Optional[CommonManifestFieldsDeployedFromSourceOrganizationType] = None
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
