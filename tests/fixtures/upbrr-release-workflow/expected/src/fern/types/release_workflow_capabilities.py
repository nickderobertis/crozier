

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_capability_features import ReleaseWorkflowCapabilityFeatures
from .release_workflow_capability_resource import ReleaseWorkflowCapabilityResource
from .release_workflow_capability_tracker import ReleaseWorkflowCapabilityTracker


class ReleaseWorkflowCapabilities(UniversalBaseModel):
    api_version: typing_extensions.Annotated[str, FieldMetadata(alias="apiVersion"), pydantic.Field(alias="apiVersion")]
    application_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="applicationVersion"), pydantic.Field(alias="applicationVersion")
    ]
    features: ReleaseWorkflowCapabilityFeatures
    image_hosts: typing_extensions.Annotated[
        typing.List[ReleaseWorkflowCapabilityResource],
        FieldMetadata(alias="imageHosts"),
        pydantic.Field(alias="imageHosts"),
    ]
    owner_id: typing_extensions.Annotated[str, FieldMetadata(alias="ownerId"), pydantic.Field(alias="ownerId")]
    scopes: typing.List[str]
    torrent_clients: typing_extensions.Annotated[
        typing.List[ReleaseWorkflowCapabilityResource],
        FieldMetadata(alias="torrentClients"),
        pydantic.Field(alias="torrentClients"),
    ]
    trackers: typing.List[ReleaseWorkflowCapabilityTracker]
    upload_option_schema_hash: typing_extensions.Annotated[
        str, FieldMetadata(alias="uploadOptionSchemaHash"), pydantic.Field(alias="uploadOptionSchemaHash")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
