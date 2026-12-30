

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.admin_config_backups_dto import AdminConfigBackupsDto
from ..types.admin_config_dto import AdminConfigDto
from ..types.admin_config_f_fmpeg_dto import AdminConfigFFmpegDto
from ..types.admin_config_image_dto import AdminConfigImageDto
from ..types.admin_config_integrity_checks_dto import AdminConfigIntegrityChecksDto
from ..types.admin_config_job_dto import AdminConfigJobDto
from ..types.admin_config_library_dto import AdminConfigLibraryDto
from ..types.admin_config_logging_dto import AdminConfigLoggingDto
from ..types.admin_config_machine_learning_dto import AdminConfigMachineLearningDto
from ..types.admin_config_map_dto import AdminConfigMapDto
from ..types.admin_config_metadata_dto import AdminConfigMetadataDto
from ..types.admin_config_new_version_check_dto import AdminConfigNewVersionCheckDto
from ..types.admin_config_nightly_tasks_dto import AdminConfigNightlyTasksDto
from ..types.admin_config_notifications_dto import AdminConfigNotificationsDto
from ..types.admin_config_o_auth_dto import AdminConfigOAuthDto
from ..types.admin_config_password_login_dto import AdminConfigPasswordLoginDto
from ..types.admin_config_reverse_geocoding_dto import AdminConfigReverseGeocodingDto
from ..types.admin_config_server_dto import AdminConfigServerDto
from ..types.admin_config_storage_template_dto import AdminConfigStorageTemplateDto
from ..types.admin_config_templates_dto import AdminConfigTemplatesDto
from ..types.admin_config_theme_dto import AdminConfigThemeDto
from ..types.admin_config_trash_dto import AdminConfigTrashDto
from ..types.admin_config_user_dto import AdminConfigUserDto
from ..types.system_config_template_storage_option_dto import SystemConfigTemplateStorageOptionDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSystemConfigClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[AdminConfigDto]:
        """
        Retrieve the current system configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AdminConfigDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "system-config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AdminConfigDto,
                    parse_obj_as(
                        type_=AdminConfigDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_config(
        self,
        *,
        backup: AdminConfigBackupsDto,
        ffmpeg: AdminConfigFFmpegDto,
        image: AdminConfigImageDto,
        integrity_checks: AdminConfigIntegrityChecksDto,
        job: AdminConfigJobDto,
        library: AdminConfigLibraryDto,
        logging: AdminConfigLoggingDto,
        machine_learning: AdminConfigMachineLearningDto,
        map_: AdminConfigMapDto,
        metadata: AdminConfigMetadataDto,
        new_version_check: AdminConfigNewVersionCheckDto,
        nightly_tasks: AdminConfigNightlyTasksDto,
        notifications: AdminConfigNotificationsDto,
        oauth: AdminConfigOAuthDto,
        password_login: AdminConfigPasswordLoginDto,
        reverse_geocoding: AdminConfigReverseGeocodingDto,
        server: AdminConfigServerDto,
        storage_template: AdminConfigStorageTemplateDto,
        templates: AdminConfigTemplatesDto,
        theme: AdminConfigThemeDto,
        trash: AdminConfigTrashDto,
        user: AdminConfigUserDto,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AdminConfigDto]:
        """
        Update the system configuration with a new system configuration.

        Parameters
        ----------
        backup : AdminConfigBackupsDto

        ffmpeg : AdminConfigFFmpegDto

        image : AdminConfigImageDto

        integrity_checks : AdminConfigIntegrityChecksDto

        job : AdminConfigJobDto

        library : AdminConfigLibraryDto

        logging : AdminConfigLoggingDto

        machine_learning : AdminConfigMachineLearningDto

        map_ : AdminConfigMapDto

        metadata : AdminConfigMetadataDto

        new_version_check : AdminConfigNewVersionCheckDto

        nightly_tasks : AdminConfigNightlyTasksDto

        notifications : AdminConfigNotificationsDto

        oauth : AdminConfigOAuthDto

        password_login : AdminConfigPasswordLoginDto

        reverse_geocoding : AdminConfigReverseGeocodingDto

        server : AdminConfigServerDto

        storage_template : AdminConfigStorageTemplateDto

        templates : AdminConfigTemplatesDto

        theme : AdminConfigThemeDto

        trash : AdminConfigTrashDto

        user : AdminConfigUserDto

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AdminConfigDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "system-config",
            method="PUT",
            json={
                "backup": convert_and_respect_annotation_metadata(
                    object_=backup, annotation=AdminConfigBackupsDto, direction="write"
                ),
                "ffmpeg": convert_and_respect_annotation_metadata(
                    object_=ffmpeg, annotation=AdminConfigFFmpegDto, direction="write"
                ),
                "image": convert_and_respect_annotation_metadata(
                    object_=image, annotation=AdminConfigImageDto, direction="write"
                ),
                "integrityChecks": convert_and_respect_annotation_metadata(
                    object_=integrity_checks, annotation=AdminConfigIntegrityChecksDto, direction="write"
                ),
                "job": convert_and_respect_annotation_metadata(
                    object_=job, annotation=AdminConfigJobDto, direction="write"
                ),
                "library": convert_and_respect_annotation_metadata(
                    object_=library, annotation=AdminConfigLibraryDto, direction="write"
                ),
                "logging": convert_and_respect_annotation_metadata(
                    object_=logging, annotation=AdminConfigLoggingDto, direction="write"
                ),
                "machineLearning": convert_and_respect_annotation_metadata(
                    object_=machine_learning, annotation=AdminConfigMachineLearningDto, direction="write"
                ),
                "map": convert_and_respect_annotation_metadata(
                    object_=map_, annotation=AdminConfigMapDto, direction="write"
                ),
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=AdminConfigMetadataDto, direction="write"
                ),
                "newVersionCheck": convert_and_respect_annotation_metadata(
                    object_=new_version_check, annotation=AdminConfigNewVersionCheckDto, direction="write"
                ),
                "nightlyTasks": convert_and_respect_annotation_metadata(
                    object_=nightly_tasks, annotation=AdminConfigNightlyTasksDto, direction="write"
                ),
                "notifications": convert_and_respect_annotation_metadata(
                    object_=notifications, annotation=AdminConfigNotificationsDto, direction="write"
                ),
                "oauth": convert_and_respect_annotation_metadata(
                    object_=oauth, annotation=AdminConfigOAuthDto, direction="write"
                ),
                "passwordLogin": convert_and_respect_annotation_metadata(
                    object_=password_login, annotation=AdminConfigPasswordLoginDto, direction="write"
                ),
                "reverseGeocoding": convert_and_respect_annotation_metadata(
                    object_=reverse_geocoding, annotation=AdminConfigReverseGeocodingDto, direction="write"
                ),
                "server": convert_and_respect_annotation_metadata(
                    object_=server, annotation=AdminConfigServerDto, direction="write"
                ),
                "storageTemplate": convert_and_respect_annotation_metadata(
                    object_=storage_template, annotation=AdminConfigStorageTemplateDto, direction="write"
                ),
                "templates": convert_and_respect_annotation_metadata(
                    object_=templates, annotation=AdminConfigTemplatesDto, direction="write"
                ),
                "theme": convert_and_respect_annotation_metadata(
                    object_=theme, annotation=AdminConfigThemeDto, direction="write"
                ),
                "trash": convert_and_respect_annotation_metadata(
                    object_=trash, annotation=AdminConfigTrashDto, direction="write"
                ),
                "user": convert_and_respect_annotation_metadata(
                    object_=user, annotation=AdminConfigUserDto, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AdminConfigDto,
                    parse_obj_as(
                        type_=AdminConfigDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_config_defaults(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AdminConfigDto]:
        """
        Retrieve the default values for the system configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AdminConfigDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "system-config/defaults",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AdminConfigDto,
                    parse_obj_as(
                        type_=AdminConfigDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_storage_template_options(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SystemConfigTemplateStorageOptionDto]:
        """
        Retrieve exemplary storage template options.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SystemConfigTemplateStorageOptionDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "system-config/storage-template-options",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SystemConfigTemplateStorageOptionDto,
                    parse_obj_as(
                        type_=SystemConfigTemplateStorageOptionDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawSystemConfigClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AdminConfigDto]:
        """
        Retrieve the current system configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AdminConfigDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "system-config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AdminConfigDto,
                    parse_obj_as(
                        type_=AdminConfigDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_config(
        self,
        *,
        backup: AdminConfigBackupsDto,
        ffmpeg: AdminConfigFFmpegDto,
        image: AdminConfigImageDto,
        integrity_checks: AdminConfigIntegrityChecksDto,
        job: AdminConfigJobDto,
        library: AdminConfigLibraryDto,
        logging: AdminConfigLoggingDto,
        machine_learning: AdminConfigMachineLearningDto,
        map_: AdminConfigMapDto,
        metadata: AdminConfigMetadataDto,
        new_version_check: AdminConfigNewVersionCheckDto,
        nightly_tasks: AdminConfigNightlyTasksDto,
        notifications: AdminConfigNotificationsDto,
        oauth: AdminConfigOAuthDto,
        password_login: AdminConfigPasswordLoginDto,
        reverse_geocoding: AdminConfigReverseGeocodingDto,
        server: AdminConfigServerDto,
        storage_template: AdminConfigStorageTemplateDto,
        templates: AdminConfigTemplatesDto,
        theme: AdminConfigThemeDto,
        trash: AdminConfigTrashDto,
        user: AdminConfigUserDto,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AdminConfigDto]:
        """
        Update the system configuration with a new system configuration.

        Parameters
        ----------
        backup : AdminConfigBackupsDto

        ffmpeg : AdminConfigFFmpegDto

        image : AdminConfigImageDto

        integrity_checks : AdminConfigIntegrityChecksDto

        job : AdminConfigJobDto

        library : AdminConfigLibraryDto

        logging : AdminConfigLoggingDto

        machine_learning : AdminConfigMachineLearningDto

        map_ : AdminConfigMapDto

        metadata : AdminConfigMetadataDto

        new_version_check : AdminConfigNewVersionCheckDto

        nightly_tasks : AdminConfigNightlyTasksDto

        notifications : AdminConfigNotificationsDto

        oauth : AdminConfigOAuthDto

        password_login : AdminConfigPasswordLoginDto

        reverse_geocoding : AdminConfigReverseGeocodingDto

        server : AdminConfigServerDto

        storage_template : AdminConfigStorageTemplateDto

        templates : AdminConfigTemplatesDto

        theme : AdminConfigThemeDto

        trash : AdminConfigTrashDto

        user : AdminConfigUserDto

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AdminConfigDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "system-config",
            method="PUT",
            json={
                "backup": convert_and_respect_annotation_metadata(
                    object_=backup, annotation=AdminConfigBackupsDto, direction="write"
                ),
                "ffmpeg": convert_and_respect_annotation_metadata(
                    object_=ffmpeg, annotation=AdminConfigFFmpegDto, direction="write"
                ),
                "image": convert_and_respect_annotation_metadata(
                    object_=image, annotation=AdminConfigImageDto, direction="write"
                ),
                "integrityChecks": convert_and_respect_annotation_metadata(
                    object_=integrity_checks, annotation=AdminConfigIntegrityChecksDto, direction="write"
                ),
                "job": convert_and_respect_annotation_metadata(
                    object_=job, annotation=AdminConfigJobDto, direction="write"
                ),
                "library": convert_and_respect_annotation_metadata(
                    object_=library, annotation=AdminConfigLibraryDto, direction="write"
                ),
                "logging": convert_and_respect_annotation_metadata(
                    object_=logging, annotation=AdminConfigLoggingDto, direction="write"
                ),
                "machineLearning": convert_and_respect_annotation_metadata(
                    object_=machine_learning, annotation=AdminConfigMachineLearningDto, direction="write"
                ),
                "map": convert_and_respect_annotation_metadata(
                    object_=map_, annotation=AdminConfigMapDto, direction="write"
                ),
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=AdminConfigMetadataDto, direction="write"
                ),
                "newVersionCheck": convert_and_respect_annotation_metadata(
                    object_=new_version_check, annotation=AdminConfigNewVersionCheckDto, direction="write"
                ),
                "nightlyTasks": convert_and_respect_annotation_metadata(
                    object_=nightly_tasks, annotation=AdminConfigNightlyTasksDto, direction="write"
                ),
                "notifications": convert_and_respect_annotation_metadata(
                    object_=notifications, annotation=AdminConfigNotificationsDto, direction="write"
                ),
                "oauth": convert_and_respect_annotation_metadata(
                    object_=oauth, annotation=AdminConfigOAuthDto, direction="write"
                ),
                "passwordLogin": convert_and_respect_annotation_metadata(
                    object_=password_login, annotation=AdminConfigPasswordLoginDto, direction="write"
                ),
                "reverseGeocoding": convert_and_respect_annotation_metadata(
                    object_=reverse_geocoding, annotation=AdminConfigReverseGeocodingDto, direction="write"
                ),
                "server": convert_and_respect_annotation_metadata(
                    object_=server, annotation=AdminConfigServerDto, direction="write"
                ),
                "storageTemplate": convert_and_respect_annotation_metadata(
                    object_=storage_template, annotation=AdminConfigStorageTemplateDto, direction="write"
                ),
                "templates": convert_and_respect_annotation_metadata(
                    object_=templates, annotation=AdminConfigTemplatesDto, direction="write"
                ),
                "theme": convert_and_respect_annotation_metadata(
                    object_=theme, annotation=AdminConfigThemeDto, direction="write"
                ),
                "trash": convert_and_respect_annotation_metadata(
                    object_=trash, annotation=AdminConfigTrashDto, direction="write"
                ),
                "user": convert_and_respect_annotation_metadata(
                    object_=user, annotation=AdminConfigUserDto, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AdminConfigDto,
                    parse_obj_as(
                        type_=AdminConfigDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_config_defaults(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AdminConfigDto]:
        """
        Retrieve the default values for the system configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AdminConfigDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "system-config/defaults",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AdminConfigDto,
                    parse_obj_as(
                        type_=AdminConfigDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_storage_template_options(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SystemConfigTemplateStorageOptionDto]:
        """
        Retrieve exemplary storage template options.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SystemConfigTemplateStorageOptionDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "system-config/storage-template-options",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SystemConfigTemplateStorageOptionDto,
                    parse_obj_as(
                        type_=SystemConfigTemplateStorageOptionDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
