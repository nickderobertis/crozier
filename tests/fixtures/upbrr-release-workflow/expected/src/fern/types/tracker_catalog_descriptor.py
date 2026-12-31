

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tracker_capability_descriptor import TrackerCapabilityDescriptor
from .tracker_catalog_field import TrackerCatalogField
from .tracker_id import TrackerId
from .workflow_fingerprint import WorkflowFingerprint


class TrackerCatalogDescriptor(UniversalBaseModel):
    aliases: typing.Optional[typing.List[str]] = None
    base_url: typing_extensions.Annotated[str, FieldMetadata(alias="baseUrl"), pydantic.Field(alias="baseUrl")]
    capabilities: TrackerCapabilityDescriptor
    configuration_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerCatalogField]],
        FieldMetadata(alias="configurationFields"),
        pydantic.Field(alias="configurationFields"),
    ] = None
    description_group: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="descriptionGroup"), pydantic.Field(alias="descriptionGroup")
    ] = None
    display_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ]
    family: str
    metadata_locale: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="metadataLocale"), pydantic.Field(alias="metadataLocale")
    ] = None
    policy_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="policyFingerprint"), pydantic.Field(alias="policyFingerprint")
    ]
    projector_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="projectorVersion"), pydantic.Field(alias="projectorVersion")
    ]
    tracker_id: typing_extensions.Annotated[
        TrackerId, FieldMetadata(alias="trackerId"), pydantic.Field(alias="trackerId")
    ]
    upload_content_mode: typing_extensions.Annotated[
        str, FieldMetadata(alias="uploadContentMode"), pydantic.Field(alias="uploadContentMode")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
