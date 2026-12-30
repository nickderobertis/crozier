

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1project_status_access_control_mode import (
    GoogleCloudContentwarehouseV1ProjectStatusAccessControlMode,
)
from .google_cloud_contentwarehouse_v1project_status_database_type import (
    GoogleCloudContentwarehouseV1ProjectStatusDatabaseType,
)
from .google_cloud_contentwarehouse_v1project_status_state import GoogleCloudContentwarehouseV1ProjectStatusState


class GoogleCloudContentwarehouseV1ProjectStatus(UniversalBaseModel):
    """
    Status of a project, including the project state, dbType, aclMode and etc.
    """

    access_control_mode: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1ProjectStatusAccessControlMode],
        FieldMetadata(alias="accessControlMode"),
        pydantic.Field(alias="accessControlMode", description="Access control mode."),
    ] = None
    """
    Access control mode.
    """

    database_type: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1ProjectStatusDatabaseType],
        FieldMetadata(alias="databaseType"),
        pydantic.Field(alias="databaseType", description="Database type."),
    ] = None
    """
    Database type.
    """

    document_creator_default_role: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentCreatorDefaultRole"),
        pydantic.Field(
            alias="documentCreatorDefaultRole", description="The default role for the person who create a document."
        ),
    ] = None
    """
    The default role for the person who create a document.
    """

    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    The location of the queried project.
    """

    qa_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="qaEnabled"),
        pydantic.Field(alias="qaEnabled", description="If the qa is enabled on this project."),
    ] = None
    """
    If the qa is enabled on this project.
    """

    state: typing.Optional[GoogleCloudContentwarehouseV1ProjectStatusState] = pydantic.Field(default=None)
    """
    State of the project.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
