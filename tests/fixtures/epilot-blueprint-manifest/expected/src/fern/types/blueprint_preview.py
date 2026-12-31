

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .blueprint_preview_description import BlueprintPreviewDescription
from .blueprint_preview_required_features import BlueprintPreviewRequiredFeatures
from .blueprint_preview_source_type import BlueprintPreviewSourceType
from .blueprint_preview_sync_engine import BlueprintPreviewSyncEngine
from .blueprint_resource import BlueprintResource
from .caller_identity import CallerIdentity


class BlueprintPreview(UniversalBaseModel):
    """
    Preview data for a blueprint before installation. Stored temporarily with TTL.
    """

    id: str = pydantic.Field()
    """
    Unique preview ID
    """

    org_id: str = pydantic.Field()
    """
    Organization ID
    """

    title: str
    description: typing.Optional[BlueprintPreviewDescription] = None
    version: typing.Optional[str] = None
    slug: typing.Optional[str] = None
    source_type: BlueprintPreviewSourceType
    sync_engine: typing.Optional[BlueprintPreviewSyncEngine] = pydantic.Field(default=None)
    """
    Engine that must install this preview, detected from the uploaded archive's own format (never from a feature flag or request parameter). `v3` is only reported for a correctly shaped and validly signed V3 package. Clients must install a `v3` preview through `POST /v3/blueprint-manifest/blueprint:install` and a `terraform` preview through `POST /v2/blueprint-manifest/blueprints:install`. Absent only on previews created before format detection shipped; treat an absent value as `terraform`.
    """

    blueprint_file_s3key: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="blueprint_file_s3_key"),
        pydantic.Field(alias="blueprint_file_s3_key", description="S3 key of the blueprint zip file"),
    ]
    """
    S3 key of the blueprint zip file
    """

    is_verified: bool
    docs_url: typing.Optional[str] = None
    recommended_apps: typing.Optional[typing.List[str]] = None
    required_features: typing.Optional[BlueprintPreviewRequiredFeatures] = None
    created_at: dt.datetime
    created_by: CallerIdentity
    is_updating: bool = pydantic.Field()
    """
    Whether the blueprint is updating to the latest version in the marketplace
    """

    resources: typing.List[BlueprintResource]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
