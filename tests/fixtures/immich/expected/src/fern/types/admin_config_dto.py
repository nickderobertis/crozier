

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .admin_config_backups_dto import AdminConfigBackupsDto
from .admin_config_f_fmpeg_dto import AdminConfigFFmpegDto
from .admin_config_image_dto import AdminConfigImageDto
from .admin_config_integrity_checks_dto import AdminConfigIntegrityChecksDto
from .admin_config_job_dto import AdminConfigJobDto
from .admin_config_library_dto import AdminConfigLibraryDto
from .admin_config_logging_dto import AdminConfigLoggingDto
from .admin_config_machine_learning_dto import AdminConfigMachineLearningDto
from .admin_config_map_dto import AdminConfigMapDto
from .admin_config_metadata_dto import AdminConfigMetadataDto
from .admin_config_new_version_check_dto import AdminConfigNewVersionCheckDto
from .admin_config_nightly_tasks_dto import AdminConfigNightlyTasksDto
from .admin_config_notifications_dto import AdminConfigNotificationsDto
from .admin_config_o_auth_dto import AdminConfigOAuthDto
from .admin_config_password_login_dto import AdminConfigPasswordLoginDto
from .admin_config_reverse_geocoding_dto import AdminConfigReverseGeocodingDto
from .admin_config_server_dto import AdminConfigServerDto
from .admin_config_storage_template_dto import AdminConfigStorageTemplateDto
from .admin_config_templates_dto import AdminConfigTemplatesDto
from .admin_config_theme_dto import AdminConfigThemeDto
from .admin_config_trash_dto import AdminConfigTrashDto
from .admin_config_user_dto import AdminConfigUserDto


class AdminConfigDto(UniversalBaseModel):
    """
    Configuration properties that are visible to the admin
    """

    backup: AdminConfigBackupsDto
    ffmpeg: AdminConfigFFmpegDto
    image: AdminConfigImageDto
    integrity_checks: typing_extensions.Annotated[
        AdminConfigIntegrityChecksDto, FieldMetadata(alias="integrityChecks"), pydantic.Field(alias="integrityChecks")
    ]
    job: AdminConfigJobDto
    library: AdminConfigLibraryDto
    logging: AdminConfigLoggingDto
    machine_learning: typing_extensions.Annotated[
        AdminConfigMachineLearningDto, FieldMetadata(alias="machineLearning"), pydantic.Field(alias="machineLearning")
    ]
    map_: typing_extensions.Annotated[AdminConfigMapDto, FieldMetadata(alias="map"), pydantic.Field(alias="map")]
    metadata: AdminConfigMetadataDto
    new_version_check: typing_extensions.Annotated[
        AdminConfigNewVersionCheckDto, FieldMetadata(alias="newVersionCheck"), pydantic.Field(alias="newVersionCheck")
    ]
    nightly_tasks: typing_extensions.Annotated[
        AdminConfigNightlyTasksDto, FieldMetadata(alias="nightlyTasks"), pydantic.Field(alias="nightlyTasks")
    ]
    notifications: AdminConfigNotificationsDto
    oauth: AdminConfigOAuthDto
    password_login: typing_extensions.Annotated[
        AdminConfigPasswordLoginDto, FieldMetadata(alias="passwordLogin"), pydantic.Field(alias="passwordLogin")
    ]
    reverse_geocoding: typing_extensions.Annotated[
        AdminConfigReverseGeocodingDto,
        FieldMetadata(alias="reverseGeocoding"),
        pydantic.Field(alias="reverseGeocoding"),
    ]
    server: AdminConfigServerDto
    storage_template: typing_extensions.Annotated[
        AdminConfigStorageTemplateDto, FieldMetadata(alias="storageTemplate"), pydantic.Field(alias="storageTemplate")
    ]
    templates: AdminConfigTemplatesDto
    theme: AdminConfigThemeDto
    trash: AdminConfigTrashDto
    user: AdminConfigUserDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
