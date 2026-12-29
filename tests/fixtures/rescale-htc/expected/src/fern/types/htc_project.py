

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htc_region_settings import HtcRegionSettings
from .rescale_region import RescaleRegion


class HtcProject(UniversalBaseModel):
    project_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="projectId"), pydantic.Field(alias="projectId")
    ] = None
    project_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="projectName"), pydantic.Field(alias="projectName")
    ]
    project_description: typing_extensions.Annotated[
        str, FieldMetadata(alias="projectDescription"), pydantic.Field(alias="projectDescription")
    ]
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    workspace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workspaceId"), pydantic.Field(alias="workspaceId")
    ] = None
    organization_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="organizationCode"), pydantic.Field(alias="organizationCode")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    container_registry: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="containerRegistry"), pydantic.Field(alias="containerRegistry")
    ] = None
    repositories: typing.Optional[typing.List[str]] = None
    regions: typing.Optional[typing.List[RescaleRegion]] = None
    region_settings: typing_extensions.Annotated[
        typing.Optional[typing.List[HtcRegionSettings]],
        FieldMetadata(alias="regionSettings"),
        pydantic.Field(alias="regionSettings"),
    ] = None
    project_folder_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="projectFolderPath"), pydantic.Field(alias="projectFolderPath")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
