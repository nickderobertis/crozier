

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .create_plan_request_manifest_file_path_deployed_from_source_organization_type import (
    CreatePlanRequestManifestFilePathDeployedFromSourceOrganizationType,
)


class CreatePlanRequestManifestFilePathDeployedFrom(UniversalBaseModel):
    source_organization_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="sourceOrganizationId"), pydantic.Field(alias="sourceOrganizationId")
    ]
    source_manifest_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="sourceManifestId"), pydantic.Field(alias="sourceManifestId")
    ]
    source_organization_type: typing_extensions.Annotated[
        CreatePlanRequestManifestFilePathDeployedFromSourceOrganizationType,
        FieldMetadata(alias="sourceOrganizationType"),
        pydantic.Field(alias="sourceOrganizationType"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
