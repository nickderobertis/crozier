

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .delete_htc_projects_project_id_tasks_task_id_response_lifecycle_status import (
    DeleteHtcProjectsProjectIdTasksTaskIdResponseLifecycleStatus,
)


class DeleteHtcProjectsProjectIdTasksTaskIdResponse(UniversalBaseModel):
    project_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="projectId"), pydantic.Field(alias="projectId")
    ] = None
    task_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taskId"), pydantic.Field(alias="taskId")
    ] = None
    task_name: typing_extensions.Annotated[str, FieldMetadata(alias="taskName"), pydantic.Field(alias="taskName")]
    task_description: typing_extensions.Annotated[
        str, FieldMetadata(alias="taskDescription"), pydantic.Field(alias="taskDescription")
    ]
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    last_active_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastActiveAt"), pydantic.Field(alias="lastActiveAt")
    ] = None
    archived_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="archivedAt"), pydantic.Field(alias="archivedAt")
    ] = None
    deleted_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deletedAt"), pydantic.Field(alias="deletedAt")
    ] = None
    workspace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workspaceId"), pydantic.Field(alias="workspaceId")
    ] = None
    task_folder_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="taskFolderPath"), pydantic.Field(alias="taskFolderPath")
    ] = None
    lifecycle_status: typing_extensions.Annotated[
        typing.Optional[DeleteHtcProjectsProjectIdTasksTaskIdResponseLifecycleStatus],
        FieldMetadata(alias="lifecycleStatus"),
        pydantic.Field(alias="lifecycleStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
