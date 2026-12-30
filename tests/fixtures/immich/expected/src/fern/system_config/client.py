

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from .raw_client import AsyncRawSystemConfigClient, RawSystemConfigClient


OMIT = typing.cast(typing.Any, ...)


class SystemConfigClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSystemConfigClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSystemConfigClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSystemConfigClient
        """
        return self._raw_client

    def get_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> AdminConfigDto:
        """
        Retrieve the current system configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminConfigDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.system_config.get_config()
        """
        _response = self._raw_client.get_config(request_options=request_options)
        return _response.data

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
    ) -> AdminConfigDto:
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
        AdminConfigDto


        Examples
        --------
        from fern import (
            AdminConfigBackupsDto,
            AdminConfigClipDto,
            AdminConfigDatabaseBackupDto,
            AdminConfigDuplicateDetectionDto,
            AdminConfigFacesDto,
            AdminConfigFacialRecognitionDto,
            AdminConfigFFmpegDto,
            AdminConfigFFmpegRealtimeDto,
            AdminConfigGeneratedFullsizeImageDto,
            AdminConfigGeneratedImageDto,
            AdminConfigImageDto,
            AdminConfigIntegrityChecksDto,
            AdminConfigIntegrityChecksumJobDto,
            AdminConfigIntegrityJobDto,
            AdminConfigJobDto,
            AdminConfigJobSettingsDto,
            AdminConfigLibraryDto,
            AdminConfigLibraryScanDto,
            AdminConfigLibraryWatchDto,
            AdminConfigLoggingDto,
            AdminConfigMachineLearningAvailabilityChecksDto,
            AdminConfigMachineLearningDto,
            AdminConfigMapDto,
            AdminConfigMetadataDto,
            AdminConfigNewVersionCheckDto,
            AdminConfigNightlyTasksDto,
            AdminConfigNotificationsDto,
            AdminConfigOAuthDto,
            AdminConfigOcrDto,
            AdminConfigPasswordLoginDto,
            AdminConfigReverseGeocodingDto,
            AdminConfigServerDto,
            AdminConfigSmtpDto,
            AdminConfigSmtpTransportDto,
            AdminConfigStorageTemplateDto,
            AdminConfigTemplateEmailsDto,
            AdminConfigTemplatesDto,
            AdminConfigThemeDto,
            AdminConfigTrashDto,
            AdminConfigUserDto,
            AudioCodec,
            Colorspace,
            CqMode,
            FernApi,
            ImageFormat,
            LogLevel,
            OAuthTokenEndpointAuthMethod,
            ReleaseChannel,
            ToneMapping,
            TranscodeHwAccel,
            TranscodePolicy,
            VideoCodec,
            VideoContainer,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.system_config.update_config(
            backup=AdminConfigBackupsDto(
                database=AdminConfigDatabaseBackupDto(
                    cron_expression="cronExpression",
                    enabled=True,
                    keep_last_amount=1,
                ),
            ),
            ffmpeg=AdminConfigFFmpegDto(
                accel=TranscodeHwAccel.NVENC,
                accel_decode=True,
                accepted_audio_codecs=[AudioCodec.MP3],
                accepted_containers=[VideoContainer.MOV],
                accepted_video_codecs=[VideoCodec.H264],
                bframes=1,
                cq_mode=CqMode.AUTO,
                crf=1,
                gop_size=1,
                max_bitrate="maxBitrate",
                preferred_hw_device="preferredHwDevice",
                preset="preset",
                realtime=AdminConfigFFmpegRealtimeDto(
                    enabled=True,
                    resolutions=[1],
                    video_codecs=[VideoCodec.H264],
                ),
                refs=1,
                target_audio_codec=AudioCodec.MP3,
                target_resolution="targetResolution",
                target_video_codec=VideoCodec.H264,
                temporal_aq=True,
                threads=1,
                tonemap=ToneMapping.HABLE,
                transcode=TranscodePolicy.ALL,
                two_pass=True,
            ),
            image=AdminConfigImageDto(
                colorspace=Colorspace.SRGB,
                extract_embedded=True,
                fullsize=AdminConfigGeneratedFullsizeImageDto(
                    enabled=True,
                    format=ImageFormat.JPEG,
                    quality=1,
                ),
                preview=AdminConfigGeneratedImageDto(
                    format=ImageFormat.JPEG,
                    quality=1,
                    size=1,
                ),
                thumbnail=AdminConfigGeneratedImageDto(
                    format=ImageFormat.JPEG,
                    quality=1,
                    size=1,
                ),
            ),
            integrity_checks=AdminConfigIntegrityChecksDto(
                checksum_files=AdminConfigIntegrityChecksumJobDto(
                    cron_expression="cronExpression",
                    enabled=True,
                    percentage_limit=1.1,
                    time_limit=1,
                ),
                missing_files=AdminConfigIntegrityJobDto(
                    cron_expression="cronExpression",
                    enabled=True,
                ),
                untracked_files=AdminConfigIntegrityJobDto(
                    cron_expression="cronExpression",
                    enabled=True,
                ),
            ),
            job=AdminConfigJobDto(
                background_task=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                editor=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                face_detection=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                integrity_check=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                library=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                metadata_extraction=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                migration=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                notifications=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                ocr=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                search=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                sidecar=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                smart_search=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                thumbnail_generation=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                video_conversion=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
                workflow=AdminConfigJobSettingsDto(
                    concurrency=1,
                ),
            ),
            library=AdminConfigLibraryDto(
                scan=AdminConfigLibraryScanDto(
                    cron_expression="cronExpression",
                    enabled=True,
                ),
                watch=AdminConfigLibraryWatchDto(
                    enabled=True,
                ),
            ),
            logging=AdminConfigLoggingDto(
                enabled=True,
                level=LogLevel.VERBOSE,
            ),
            machine_learning=AdminConfigMachineLearningDto(
                availability_checks=AdminConfigMachineLearningAvailabilityChecksDto(
                    enabled=True,
                    interval=1,
                    timeout=1,
                ),
                clip=AdminConfigClipDto(
                    enabled=True,
                    model_name="modelName",
                ),
                duplicate_detection=AdminConfigDuplicateDetectionDto(
                    enabled=True,
                    max_distance=1.1,
                ),
                enabled=True,
                facial_recognition=AdminConfigFacialRecognitionDto(
                    enabled=True,
                    max_distance=1.1,
                    min_faces=1,
                    min_score=1.1,
                    model_name="modelName",
                ),
                ocr=AdminConfigOcrDto(
                    enabled=True,
                    max_resolution=1,
                    min_detection_score=1.1,
                    min_recognition_score=1.1,
                    model_name="modelName",
                ),
                urls=["urls"],
            ),
            map_=AdminConfigMapDto(
                dark_style="darkStyle",
                enabled=True,
                light_style="lightStyle",
            ),
            metadata=AdminConfigMetadataDto(
                faces=AdminConfigFacesDto(
                    import_=True,
                ),
            ),
            new_version_check=AdminConfigNewVersionCheckDto(
                channel=ReleaseChannel.STABLE,
                enabled=True,
            ),
            nightly_tasks=AdminConfigNightlyTasksDto(
                cluster_new_faces=True,
                database_cleanup=True,
                generate_memories=True,
                missing_thumbnails=True,
                start_time="startTime",
                sync_quota_usage=True,
            ),
            notifications=AdminConfigNotificationsDto(
                smtp=AdminConfigSmtpDto(
                    enabled=True,
                    from_="from",
                    reply_to="replyTo",
                    transport=AdminConfigSmtpTransportDto(
                        host="host",
                        ignore_cert=True,
                        password="password",
                        port=1,
                        secure=True,
                        username="username",
                    ),
                ),
            ),
            oauth=AdminConfigOAuthDto(
                allow_insecure_requests=True,
                auto_launch=True,
                auto_register=True,
                button_text="buttonText",
                client_id="clientId",
                client_secret="clientSecret",
                enabled=True,
                end_session_endpoint="endSessionEndpoint",
                issuer_url="issuerUrl",
                mobile_override_enabled=True,
                mobile_redirect_uri="mobileRedirectUri",
                profile_signing_algorithm="profileSigningAlgorithm",
                prompt="prompt",
                role_claim="roleClaim",
                scope="scope",
                signing_algorithm="signingAlgorithm",
                storage_label_claim="storageLabelClaim",
                storage_quota_claim="storageQuotaClaim",
                timeout=1,
                token_endpoint_auth_method=OAuthTokenEndpointAuthMethod.CLIENT_SECRET_POST,
            ),
            password_login=AdminConfigPasswordLoginDto(
                enabled=True,
            ),
            reverse_geocoding=AdminConfigReverseGeocodingDto(
                enabled=True,
            ),
            server=AdminConfigServerDto(
                external_domain="externalDomain",
                login_page_message="loginPageMessage",
                public_users=True,
            ),
            storage_template=AdminConfigStorageTemplateDto(
                enabled=True,
                hash_verification_enabled=True,
                template="template",
            ),
            templates=AdminConfigTemplatesDto(
                email=AdminConfigTemplateEmailsDto(
                    album_invite_template="albumInviteTemplate",
                    album_update_template="albumUpdateTemplate",
                    welcome_template="welcomeTemplate",
                ),
            ),
            theme=AdminConfigThemeDto(
                custom_css="customCss",
            ),
            trash=AdminConfigTrashDto(
                days=1,
                enabled=True,
            ),
            user=AdminConfigUserDto(
                delete_delay=1,
            ),
        )
        """
        _response = self._raw_client.update_config(
            backup=backup,
            ffmpeg=ffmpeg,
            image=image,
            integrity_checks=integrity_checks,
            job=job,
            library=library,
            logging=logging,
            machine_learning=machine_learning,
            map_=map_,
            metadata=metadata,
            new_version_check=new_version_check,
            nightly_tasks=nightly_tasks,
            notifications=notifications,
            oauth=oauth,
            password_login=password_login,
            reverse_geocoding=reverse_geocoding,
            server=server,
            storage_template=storage_template,
            templates=templates,
            theme=theme,
            trash=trash,
            user=user,
            request_options=request_options,
        )
        return _response.data

    def get_config_defaults(self, *, request_options: typing.Optional[RequestOptions] = None) -> AdminConfigDto:
        """
        Retrieve the default values for the system configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminConfigDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.system_config.get_config_defaults()
        """
        _response = self._raw_client.get_config_defaults(request_options=request_options)
        return _response.data

    def get_storage_template_options(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SystemConfigTemplateStorageOptionDto:
        """
        Retrieve exemplary storage template options.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemConfigTemplateStorageOptionDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.system_config.get_storage_template_options()
        """
        _response = self._raw_client.get_storage_template_options(request_options=request_options)
        return _response.data


class AsyncSystemConfigClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSystemConfigClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSystemConfigClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSystemConfigClient
        """
        return self._raw_client

    async def get_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> AdminConfigDto:
        """
        Retrieve the current system configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminConfigDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system_config.get_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config(request_options=request_options)
        return _response.data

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
    ) -> AdminConfigDto:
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
        AdminConfigDto


        Examples
        --------
        import asyncio

        from fern import (
            AdminConfigBackupsDto,
            AdminConfigClipDto,
            AdminConfigDatabaseBackupDto,
            AdminConfigDuplicateDetectionDto,
            AdminConfigFacesDto,
            AdminConfigFacialRecognitionDto,
            AdminConfigFFmpegDto,
            AdminConfigFFmpegRealtimeDto,
            AdminConfigGeneratedFullsizeImageDto,
            AdminConfigGeneratedImageDto,
            AdminConfigImageDto,
            AdminConfigIntegrityChecksDto,
            AdminConfigIntegrityChecksumJobDto,
            AdminConfigIntegrityJobDto,
            AdminConfigJobDto,
            AdminConfigJobSettingsDto,
            AdminConfigLibraryDto,
            AdminConfigLibraryScanDto,
            AdminConfigLibraryWatchDto,
            AdminConfigLoggingDto,
            AdminConfigMachineLearningAvailabilityChecksDto,
            AdminConfigMachineLearningDto,
            AdminConfigMapDto,
            AdminConfigMetadataDto,
            AdminConfigNewVersionCheckDto,
            AdminConfigNightlyTasksDto,
            AdminConfigNotificationsDto,
            AdminConfigOAuthDto,
            AdminConfigOcrDto,
            AdminConfigPasswordLoginDto,
            AdminConfigReverseGeocodingDto,
            AdminConfigServerDto,
            AdminConfigSmtpDto,
            AdminConfigSmtpTransportDto,
            AdminConfigStorageTemplateDto,
            AdminConfigTemplateEmailsDto,
            AdminConfigTemplatesDto,
            AdminConfigThemeDto,
            AdminConfigTrashDto,
            AdminConfigUserDto,
            AsyncFernApi,
            AudioCodec,
            Colorspace,
            CqMode,
            ImageFormat,
            LogLevel,
            OAuthTokenEndpointAuthMethod,
            ReleaseChannel,
            ToneMapping,
            TranscodeHwAccel,
            TranscodePolicy,
            VideoCodec,
            VideoContainer,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system_config.update_config(
                backup=AdminConfigBackupsDto(
                    database=AdminConfigDatabaseBackupDto(
                        cron_expression="cronExpression",
                        enabled=True,
                        keep_last_amount=1,
                    ),
                ),
                ffmpeg=AdminConfigFFmpegDto(
                    accel=TranscodeHwAccel.NVENC,
                    accel_decode=True,
                    accepted_audio_codecs=[AudioCodec.MP3],
                    accepted_containers=[VideoContainer.MOV],
                    accepted_video_codecs=[VideoCodec.H264],
                    bframes=1,
                    cq_mode=CqMode.AUTO,
                    crf=1,
                    gop_size=1,
                    max_bitrate="maxBitrate",
                    preferred_hw_device="preferredHwDevice",
                    preset="preset",
                    realtime=AdminConfigFFmpegRealtimeDto(
                        enabled=True,
                        resolutions=[1],
                        video_codecs=[VideoCodec.H264],
                    ),
                    refs=1,
                    target_audio_codec=AudioCodec.MP3,
                    target_resolution="targetResolution",
                    target_video_codec=VideoCodec.H264,
                    temporal_aq=True,
                    threads=1,
                    tonemap=ToneMapping.HABLE,
                    transcode=TranscodePolicy.ALL,
                    two_pass=True,
                ),
                image=AdminConfigImageDto(
                    colorspace=Colorspace.SRGB,
                    extract_embedded=True,
                    fullsize=AdminConfigGeneratedFullsizeImageDto(
                        enabled=True,
                        format=ImageFormat.JPEG,
                        quality=1,
                    ),
                    preview=AdminConfigGeneratedImageDto(
                        format=ImageFormat.JPEG,
                        quality=1,
                        size=1,
                    ),
                    thumbnail=AdminConfigGeneratedImageDto(
                        format=ImageFormat.JPEG,
                        quality=1,
                        size=1,
                    ),
                ),
                integrity_checks=AdminConfigIntegrityChecksDto(
                    checksum_files=AdminConfigIntegrityChecksumJobDto(
                        cron_expression="cronExpression",
                        enabled=True,
                        percentage_limit=1.1,
                        time_limit=1,
                    ),
                    missing_files=AdminConfigIntegrityJobDto(
                        cron_expression="cronExpression",
                        enabled=True,
                    ),
                    untracked_files=AdminConfigIntegrityJobDto(
                        cron_expression="cronExpression",
                        enabled=True,
                    ),
                ),
                job=AdminConfigJobDto(
                    background_task=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    editor=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    face_detection=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    integrity_check=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    library=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    metadata_extraction=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    migration=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    notifications=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    ocr=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    search=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    sidecar=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    smart_search=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    thumbnail_generation=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    video_conversion=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                    workflow=AdminConfigJobSettingsDto(
                        concurrency=1,
                    ),
                ),
                library=AdminConfigLibraryDto(
                    scan=AdminConfigLibraryScanDto(
                        cron_expression="cronExpression",
                        enabled=True,
                    ),
                    watch=AdminConfigLibraryWatchDto(
                        enabled=True,
                    ),
                ),
                logging=AdminConfigLoggingDto(
                    enabled=True,
                    level=LogLevel.VERBOSE,
                ),
                machine_learning=AdminConfigMachineLearningDto(
                    availability_checks=AdminConfigMachineLearningAvailabilityChecksDto(
                        enabled=True,
                        interval=1,
                        timeout=1,
                    ),
                    clip=AdminConfigClipDto(
                        enabled=True,
                        model_name="modelName",
                    ),
                    duplicate_detection=AdminConfigDuplicateDetectionDto(
                        enabled=True,
                        max_distance=1.1,
                    ),
                    enabled=True,
                    facial_recognition=AdminConfigFacialRecognitionDto(
                        enabled=True,
                        max_distance=1.1,
                        min_faces=1,
                        min_score=1.1,
                        model_name="modelName",
                    ),
                    ocr=AdminConfigOcrDto(
                        enabled=True,
                        max_resolution=1,
                        min_detection_score=1.1,
                        min_recognition_score=1.1,
                        model_name="modelName",
                    ),
                    urls=["urls"],
                ),
                map_=AdminConfigMapDto(
                    dark_style="darkStyle",
                    enabled=True,
                    light_style="lightStyle",
                ),
                metadata=AdminConfigMetadataDto(
                    faces=AdminConfigFacesDto(
                        import_=True,
                    ),
                ),
                new_version_check=AdminConfigNewVersionCheckDto(
                    channel=ReleaseChannel.STABLE,
                    enabled=True,
                ),
                nightly_tasks=AdminConfigNightlyTasksDto(
                    cluster_new_faces=True,
                    database_cleanup=True,
                    generate_memories=True,
                    missing_thumbnails=True,
                    start_time="startTime",
                    sync_quota_usage=True,
                ),
                notifications=AdminConfigNotificationsDto(
                    smtp=AdminConfigSmtpDto(
                        enabled=True,
                        from_="from",
                        reply_to="replyTo",
                        transport=AdminConfigSmtpTransportDto(
                            host="host",
                            ignore_cert=True,
                            password="password",
                            port=1,
                            secure=True,
                            username="username",
                        ),
                    ),
                ),
                oauth=AdminConfigOAuthDto(
                    allow_insecure_requests=True,
                    auto_launch=True,
                    auto_register=True,
                    button_text="buttonText",
                    client_id="clientId",
                    client_secret="clientSecret",
                    enabled=True,
                    end_session_endpoint="endSessionEndpoint",
                    issuer_url="issuerUrl",
                    mobile_override_enabled=True,
                    mobile_redirect_uri="mobileRedirectUri",
                    profile_signing_algorithm="profileSigningAlgorithm",
                    prompt="prompt",
                    role_claim="roleClaim",
                    scope="scope",
                    signing_algorithm="signingAlgorithm",
                    storage_label_claim="storageLabelClaim",
                    storage_quota_claim="storageQuotaClaim",
                    timeout=1,
                    token_endpoint_auth_method=OAuthTokenEndpointAuthMethod.CLIENT_SECRET_POST,
                ),
                password_login=AdminConfigPasswordLoginDto(
                    enabled=True,
                ),
                reverse_geocoding=AdminConfigReverseGeocodingDto(
                    enabled=True,
                ),
                server=AdminConfigServerDto(
                    external_domain="externalDomain",
                    login_page_message="loginPageMessage",
                    public_users=True,
                ),
                storage_template=AdminConfigStorageTemplateDto(
                    enabled=True,
                    hash_verification_enabled=True,
                    template="template",
                ),
                templates=AdminConfigTemplatesDto(
                    email=AdminConfigTemplateEmailsDto(
                        album_invite_template="albumInviteTemplate",
                        album_update_template="albumUpdateTemplate",
                        welcome_template="welcomeTemplate",
                    ),
                ),
                theme=AdminConfigThemeDto(
                    custom_css="customCss",
                ),
                trash=AdminConfigTrashDto(
                    days=1,
                    enabled=True,
                ),
                user=AdminConfigUserDto(
                    delete_delay=1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_config(
            backup=backup,
            ffmpeg=ffmpeg,
            image=image,
            integrity_checks=integrity_checks,
            job=job,
            library=library,
            logging=logging,
            machine_learning=machine_learning,
            map_=map_,
            metadata=metadata,
            new_version_check=new_version_check,
            nightly_tasks=nightly_tasks,
            notifications=notifications,
            oauth=oauth,
            password_login=password_login,
            reverse_geocoding=reverse_geocoding,
            server=server,
            storage_template=storage_template,
            templates=templates,
            theme=theme,
            trash=trash,
            user=user,
            request_options=request_options,
        )
        return _response.data

    async def get_config_defaults(self, *, request_options: typing.Optional[RequestOptions] = None) -> AdminConfigDto:
        """
        Retrieve the default values for the system configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminConfigDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system_config.get_config_defaults()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config_defaults(request_options=request_options)
        return _response.data

    async def get_storage_template_options(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SystemConfigTemplateStorageOptionDto:
        """
        Retrieve exemplary storage template options.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SystemConfigTemplateStorageOptionDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system_config.get_storage_template_options()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_storage_template_options(request_options=request_options)
        return _response.data
