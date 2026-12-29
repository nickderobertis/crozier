

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Permission(enum.StrEnum):
    """
    List of permissions
    """

    ALL = "all"
    ACTIVITY_CREATE = "activity.create"
    ACTIVITY_READ = "activity.read"
    ACTIVITY_UPDATE = "activity.update"
    ACTIVITY_DELETE = "activity.delete"
    ACTIVITY_STATISTICS = "activity.statistics"
    API_KEY_CREATE = "apiKey.create"
    API_KEY_READ = "apiKey.read"
    API_KEY_UPDATE = "apiKey.update"
    API_KEY_DELETE = "apiKey.delete"
    API_KEY_ROTATE = "apiKey.rotate"
    ASSET_READ = "asset.read"
    ASSET_UPDATE = "asset.update"
    ASSET_DELETE = "asset.delete"
    ASSET_STATISTICS = "asset.statistics"
    ASSET_SHARE = "asset.share"
    ASSET_VIEW = "asset.view"
    ASSET_DOWNLOAD = "asset.download"
    ASSET_UPLOAD = "asset.upload"
    ASSET_COPY = "asset.copy"
    ASSET_DERIVE = "asset.derive"
    ASSET_FILE_READ = "assetFile.read"
    ASSET_FILE_DELETE = "assetFile.delete"
    ASSET_FILE_DOWNLOAD = "assetFile.download"
    ASSET_EDIT_GET = "asset.edit.get"
    ASSET_EDIT_CREATE = "asset.edit.create"
    ASSET_EDIT_DELETE = "asset.edit.delete"
    ALBUM_CREATE = "album.create"
    ALBUM_READ = "album.read"
    ALBUM_UPDATE = "album.update"
    ALBUM_DELETE = "album.delete"
    ALBUM_STATISTICS = "album.statistics"
    ALBUM_SHARE = "album.share"
    ALBUM_DOWNLOAD = "album.download"
    ALBUM_ASSET_CREATE = "albumAsset.create"
    ALBUM_ASSET_DELETE = "albumAsset.delete"
    ALBUM_USER_CREATE = "albumUser.create"
    ALBUM_USER_UPDATE = "albumUser.update"
    ALBUM_USER_DELETE = "albumUser.delete"
    AUTH_CHANGE_PASSWORD = "auth.changePassword"
    AUTH_DEVICE_DELETE = "authDevice.delete"
    ARCHIVE_READ = "archive.read"
    BACKUP_LIST = "backup.list"
    BACKUP_DOWNLOAD = "backup.download"
    BACKUP_UPLOAD = "backup.upload"
    BACKUP_DELETE = "backup.delete"
    CLUSTER_GROUP_READ = "clusterGroup.read"
    CLUSTER_GROUP_LEAVE = "clusterGroup.leave"
    CLUSTER_GROUP_REQUEST_CREATE = "clusterGroupRequest.create"
    CLUSTER_GROUP_REQUEST_READ = "clusterGroupRequest.read"
    CLUSTER_GROUP_REQUEST_DELETE = "clusterGroupRequest.delete"
    ADMIN_CONFIG_READ = "adminConfig.read"
    ADMIN_CONFIG_UPDATE = "adminConfig.update"
    USER_CONFIG_READ = "userConfig.read"
    DUPLICATE_READ = "duplicate.read"
    DUPLICATE_DELETE = "duplicate.delete"
    FACE_CREATE = "face.create"
    FACE_READ = "face.read"
    FACE_UPDATE = "face.update"
    FACE_DELETE = "face.delete"
    FOLDER_READ = "folder.read"
    JOB_CREATE = "job.create"
    JOB_READ = "job.read"
    LIBRARY_CREATE = "library.create"
    LIBRARY_READ = "library.read"
    LIBRARY_UPDATE = "library.update"
    LIBRARY_DELETE = "library.delete"
    LIBRARY_STATISTICS = "library.statistics"
    TIMELINE_READ = "timeline.read"
    TIMELINE_DOWNLOAD = "timeline.download"
    MAINTENANCE = "maintenance"
    MAP_READ = "map.read"
    MAP_SEARCH = "map.search"
    MEMORY_CREATE = "memory.create"
    MEMORY_READ = "memory.read"
    MEMORY_UPDATE = "memory.update"
    MEMORY_DELETE = "memory.delete"
    MEMORY_STATISTICS = "memory.statistics"
    MEMORY_ASSET_CREATE = "memoryAsset.create"
    MEMORY_ASSET_DELETE = "memoryAsset.delete"
    NOTIFICATION_CREATE = "notification.create"
    NOTIFICATION_READ = "notification.read"
    NOTIFICATION_UPDATE = "notification.update"
    NOTIFICATION_DELETE = "notification.delete"
    PARTNER_CREATE = "partner.create"
    PARTNER_READ = "partner.read"
    PARTNER_UPDATE = "partner.update"
    PARTNER_DELETE = "partner.delete"
    PERSON_CREATE = "person.create"
    PERSON_READ = "person.read"
    PERSON_UPDATE = "person.update"
    PERSON_DELETE = "person.delete"
    PERSON_STATISTICS = "person.statistics"
    PERSON_MERGE = "person.merge"
    PERSON_REASSIGN = "person.reassign"
    PIN_CODE_CREATE = "pinCode.create"
    PIN_CODE_UPDATE = "pinCode.update"
    PIN_CODE_DELETE = "pinCode.delete"
    PLUGIN_CREATE = "plugin.create"
    PLUGIN_READ = "plugin.read"
    PLUGIN_UPDATE = "plugin.update"
    PLUGIN_DELETE = "plugin.delete"
    SERVER_ABOUT = "server.about"
    SERVER_APK_LINKS = "server.apkLinks"
    SERVER_STORAGE = "server.storage"
    SERVER_STATISTICS = "server.statistics"
    SERVER_VERSION_CHECK = "server.versionCheck"
    SERVER_LICENSE_READ = "serverLicense.read"
    SERVER_LICENSE_UPDATE = "serverLicense.update"
    SERVER_LICENSE_DELETE = "serverLicense.delete"
    SESSION_CREATE = "session.create"
    SESSION_READ = "session.read"
    SESSION_UPDATE = "session.update"
    SESSION_DELETE = "session.delete"
    SESSION_LOCK = "session.lock"
    SHARED_LINK_CREATE = "sharedLink.create"
    SHARED_LINK_READ = "sharedLink.read"
    SHARED_LINK_UPDATE = "sharedLink.update"
    SHARED_LINK_DELETE = "sharedLink.delete"
    STACK_CREATE = "stack.create"
    STACK_READ = "stack.read"
    STACK_UPDATE = "stack.update"
    STACK_DELETE = "stack.delete"
    SYNC_STREAM = "sync.stream"
    SYNC_CHECKPOINT_READ = "syncCheckpoint.read"
    SYNC_CHECKPOINT_UPDATE = "syncCheckpoint.update"
    SYNC_CHECKPOINT_DELETE = "syncCheckpoint.delete"
    SYSTEM_CONFIG_READ = "systemConfig.read"
    SYSTEM_CONFIG_UPDATE = "systemConfig.update"
    SYSTEM_METADATA_READ = "systemMetadata.read"
    SYSTEM_METADATA_UPDATE = "systemMetadata.update"
    TAG_CREATE = "tag.create"
    TAG_READ = "tag.read"
    TAG_UPDATE = "tag.update"
    TAG_DELETE = "tag.delete"
    TAG_ASSET = "tag.asset"
    USER_READ = "user.read"
    USER_UPDATE = "user.update"
    USER_LICENSE_CREATE = "userLicense.create"
    USER_LICENSE_READ = "userLicense.read"
    USER_LICENSE_UPDATE = "userLicense.update"
    USER_LICENSE_DELETE = "userLicense.delete"
    USER_ONBOARDING_READ = "userOnboarding.read"
    USER_ONBOARDING_UPDATE = "userOnboarding.update"
    USER_ONBOARDING_DELETE = "userOnboarding.delete"
    USER_PREFERENCE_READ = "userPreference.read"
    USER_PREFERENCE_UPDATE = "userPreference.update"
    USER_PROFILE_IMAGE_CREATE = "userProfileImage.create"
    USER_PROFILE_IMAGE_READ = "userProfileImage.read"
    USER_PROFILE_IMAGE_UPDATE = "userProfileImage.update"
    USER_PROFILE_IMAGE_DELETE = "userProfileImage.delete"
    QUEUE_READ = "queue.read"
    QUEUE_UPDATE = "queue.update"
    QUEUE_JOB_CREATE = "queueJob.create"
    QUEUE_JOB_READ = "queueJob.read"
    QUEUE_JOB_UPDATE = "queueJob.update"
    QUEUE_JOB_DELETE = "queueJob.delete"
    WORKFLOW_CREATE = "workflow.create"
    WORKFLOW_READ = "workflow.read"
    WORKFLOW_UPDATE = "workflow.update"
    WORKFLOW_DELETE = "workflow.delete"
    WORKFLOW_LOGS = "workflow.logs"
    ADMIN_USER_CREATE = "adminUser.create"
    ADMIN_USER_READ = "adminUser.read"
    ADMIN_USER_UPDATE = "adminUser.update"
    ADMIN_USER_DELETE = "adminUser.delete"
    ADMIN_SESSION_READ = "adminSession.read"
    ADMIN_AUTH_UNLINK_ALL = "adminAuth.unlinkAll"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        activity_create: typing.Callable[[], T_Result],
        activity_read: typing.Callable[[], T_Result],
        activity_update: typing.Callable[[], T_Result],
        activity_delete: typing.Callable[[], T_Result],
        activity_statistics: typing.Callable[[], T_Result],
        api_key_create: typing.Callable[[], T_Result],
        api_key_read: typing.Callable[[], T_Result],
        api_key_update: typing.Callable[[], T_Result],
        api_key_delete: typing.Callable[[], T_Result],
        api_key_rotate: typing.Callable[[], T_Result],
        asset_read: typing.Callable[[], T_Result],
        asset_update: typing.Callable[[], T_Result],
        asset_delete: typing.Callable[[], T_Result],
        asset_statistics: typing.Callable[[], T_Result],
        asset_share: typing.Callable[[], T_Result],
        asset_view: typing.Callable[[], T_Result],
        asset_download: typing.Callable[[], T_Result],
        asset_upload: typing.Callable[[], T_Result],
        asset_copy: typing.Callable[[], T_Result],
        asset_derive: typing.Callable[[], T_Result],
        asset_file_read: typing.Callable[[], T_Result],
        asset_file_delete: typing.Callable[[], T_Result],
        asset_file_download: typing.Callable[[], T_Result],
        asset_edit_get: typing.Callable[[], T_Result],
        asset_edit_create: typing.Callable[[], T_Result],
        asset_edit_delete: typing.Callable[[], T_Result],
        album_create: typing.Callable[[], T_Result],
        album_read: typing.Callable[[], T_Result],
        album_update: typing.Callable[[], T_Result],
        album_delete: typing.Callable[[], T_Result],
        album_statistics: typing.Callable[[], T_Result],
        album_share: typing.Callable[[], T_Result],
        album_download: typing.Callable[[], T_Result],
        album_asset_create: typing.Callable[[], T_Result],
        album_asset_delete: typing.Callable[[], T_Result],
        album_user_create: typing.Callable[[], T_Result],
        album_user_update: typing.Callable[[], T_Result],
        album_user_delete: typing.Callable[[], T_Result],
        auth_change_password: typing.Callable[[], T_Result],
        auth_device_delete: typing.Callable[[], T_Result],
        archive_read: typing.Callable[[], T_Result],
        backup_list: typing.Callable[[], T_Result],
        backup_download: typing.Callable[[], T_Result],
        backup_upload: typing.Callable[[], T_Result],
        backup_delete: typing.Callable[[], T_Result],
        cluster_group_read: typing.Callable[[], T_Result],
        cluster_group_leave: typing.Callable[[], T_Result],
        cluster_group_request_create: typing.Callable[[], T_Result],
        cluster_group_request_read: typing.Callable[[], T_Result],
        cluster_group_request_delete: typing.Callable[[], T_Result],
        admin_config_read: typing.Callable[[], T_Result],
        admin_config_update: typing.Callable[[], T_Result],
        user_config_read: typing.Callable[[], T_Result],
        duplicate_read: typing.Callable[[], T_Result],
        duplicate_delete: typing.Callable[[], T_Result],
        face_create: typing.Callable[[], T_Result],
        face_read: typing.Callable[[], T_Result],
        face_update: typing.Callable[[], T_Result],
        face_delete: typing.Callable[[], T_Result],
        folder_read: typing.Callable[[], T_Result],
        job_create: typing.Callable[[], T_Result],
        job_read: typing.Callable[[], T_Result],
        library_create: typing.Callable[[], T_Result],
        library_read: typing.Callable[[], T_Result],
        library_update: typing.Callable[[], T_Result],
        library_delete: typing.Callable[[], T_Result],
        library_statistics: typing.Callable[[], T_Result],
        timeline_read: typing.Callable[[], T_Result],
        timeline_download: typing.Callable[[], T_Result],
        maintenance: typing.Callable[[], T_Result],
        map_read: typing.Callable[[], T_Result],
        map_search: typing.Callable[[], T_Result],
        memory_create: typing.Callable[[], T_Result],
        memory_read: typing.Callable[[], T_Result],
        memory_update: typing.Callable[[], T_Result],
        memory_delete: typing.Callable[[], T_Result],
        memory_statistics: typing.Callable[[], T_Result],
        memory_asset_create: typing.Callable[[], T_Result],
        memory_asset_delete: typing.Callable[[], T_Result],
        notification_create: typing.Callable[[], T_Result],
        notification_read: typing.Callable[[], T_Result],
        notification_update: typing.Callable[[], T_Result],
        notification_delete: typing.Callable[[], T_Result],
        partner_create: typing.Callable[[], T_Result],
        partner_read: typing.Callable[[], T_Result],
        partner_update: typing.Callable[[], T_Result],
        partner_delete: typing.Callable[[], T_Result],
        person_create: typing.Callable[[], T_Result],
        person_read: typing.Callable[[], T_Result],
        person_update: typing.Callable[[], T_Result],
        person_delete: typing.Callable[[], T_Result],
        person_statistics: typing.Callable[[], T_Result],
        person_merge: typing.Callable[[], T_Result],
        person_reassign: typing.Callable[[], T_Result],
        pin_code_create: typing.Callable[[], T_Result],
        pin_code_update: typing.Callable[[], T_Result],
        pin_code_delete: typing.Callable[[], T_Result],
        plugin_create: typing.Callable[[], T_Result],
        plugin_read: typing.Callable[[], T_Result],
        plugin_update: typing.Callable[[], T_Result],
        plugin_delete: typing.Callable[[], T_Result],
        server_about: typing.Callable[[], T_Result],
        server_apk_links: typing.Callable[[], T_Result],
        server_storage: typing.Callable[[], T_Result],
        server_statistics: typing.Callable[[], T_Result],
        server_version_check: typing.Callable[[], T_Result],
        server_license_read: typing.Callable[[], T_Result],
        server_license_update: typing.Callable[[], T_Result],
        server_license_delete: typing.Callable[[], T_Result],
        session_create: typing.Callable[[], T_Result],
        session_read: typing.Callable[[], T_Result],
        session_update: typing.Callable[[], T_Result],
        session_delete: typing.Callable[[], T_Result],
        session_lock: typing.Callable[[], T_Result],
        shared_link_create: typing.Callable[[], T_Result],
        shared_link_read: typing.Callable[[], T_Result],
        shared_link_update: typing.Callable[[], T_Result],
        shared_link_delete: typing.Callable[[], T_Result],
        stack_create: typing.Callable[[], T_Result],
        stack_read: typing.Callable[[], T_Result],
        stack_update: typing.Callable[[], T_Result],
        stack_delete: typing.Callable[[], T_Result],
        sync_stream: typing.Callable[[], T_Result],
        sync_checkpoint_read: typing.Callable[[], T_Result],
        sync_checkpoint_update: typing.Callable[[], T_Result],
        sync_checkpoint_delete: typing.Callable[[], T_Result],
        system_config_read: typing.Callable[[], T_Result],
        system_config_update: typing.Callable[[], T_Result],
        system_metadata_read: typing.Callable[[], T_Result],
        system_metadata_update: typing.Callable[[], T_Result],
        tag_create: typing.Callable[[], T_Result],
        tag_read: typing.Callable[[], T_Result],
        tag_update: typing.Callable[[], T_Result],
        tag_delete: typing.Callable[[], T_Result],
        tag_asset: typing.Callable[[], T_Result],
        user_read: typing.Callable[[], T_Result],
        user_update: typing.Callable[[], T_Result],
        user_license_create: typing.Callable[[], T_Result],
        user_license_read: typing.Callable[[], T_Result],
        user_license_update: typing.Callable[[], T_Result],
        user_license_delete: typing.Callable[[], T_Result],
        user_onboarding_read: typing.Callable[[], T_Result],
        user_onboarding_update: typing.Callable[[], T_Result],
        user_onboarding_delete: typing.Callable[[], T_Result],
        user_preference_read: typing.Callable[[], T_Result],
        user_preference_update: typing.Callable[[], T_Result],
        user_profile_image_create: typing.Callable[[], T_Result],
        user_profile_image_read: typing.Callable[[], T_Result],
        user_profile_image_update: typing.Callable[[], T_Result],
        user_profile_image_delete: typing.Callable[[], T_Result],
        queue_read: typing.Callable[[], T_Result],
        queue_update: typing.Callable[[], T_Result],
        queue_job_create: typing.Callable[[], T_Result],
        queue_job_read: typing.Callable[[], T_Result],
        queue_job_update: typing.Callable[[], T_Result],
        queue_job_delete: typing.Callable[[], T_Result],
        workflow_create: typing.Callable[[], T_Result],
        workflow_read: typing.Callable[[], T_Result],
        workflow_update: typing.Callable[[], T_Result],
        workflow_delete: typing.Callable[[], T_Result],
        workflow_logs: typing.Callable[[], T_Result],
        admin_user_create: typing.Callable[[], T_Result],
        admin_user_read: typing.Callable[[], T_Result],
        admin_user_update: typing.Callable[[], T_Result],
        admin_user_delete: typing.Callable[[], T_Result],
        admin_session_read: typing.Callable[[], T_Result],
        admin_auth_unlink_all: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Permission.ALL:
            return all_()
        if self is Permission.ACTIVITY_CREATE:
            return activity_create()
        if self is Permission.ACTIVITY_READ:
            return activity_read()
        if self is Permission.ACTIVITY_UPDATE:
            return activity_update()
        if self is Permission.ACTIVITY_DELETE:
            return activity_delete()
        if self is Permission.ACTIVITY_STATISTICS:
            return activity_statistics()
        if self is Permission.API_KEY_CREATE:
            return api_key_create()
        if self is Permission.API_KEY_READ:
            return api_key_read()
        if self is Permission.API_KEY_UPDATE:
            return api_key_update()
        if self is Permission.API_KEY_DELETE:
            return api_key_delete()
        if self is Permission.API_KEY_ROTATE:
            return api_key_rotate()
        if self is Permission.ASSET_READ:
            return asset_read()
        if self is Permission.ASSET_UPDATE:
            return asset_update()
        if self is Permission.ASSET_DELETE:
            return asset_delete()
        if self is Permission.ASSET_STATISTICS:
            return asset_statistics()
        if self is Permission.ASSET_SHARE:
            return asset_share()
        if self is Permission.ASSET_VIEW:
            return asset_view()
        if self is Permission.ASSET_DOWNLOAD:
            return asset_download()
        if self is Permission.ASSET_UPLOAD:
            return asset_upload()
        if self is Permission.ASSET_COPY:
            return asset_copy()
        if self is Permission.ASSET_DERIVE:
            return asset_derive()
        if self is Permission.ASSET_FILE_READ:
            return asset_file_read()
        if self is Permission.ASSET_FILE_DELETE:
            return asset_file_delete()
        if self is Permission.ASSET_FILE_DOWNLOAD:
            return asset_file_download()
        if self is Permission.ASSET_EDIT_GET:
            return asset_edit_get()
        if self is Permission.ASSET_EDIT_CREATE:
            return asset_edit_create()
        if self is Permission.ASSET_EDIT_DELETE:
            return asset_edit_delete()
        if self is Permission.ALBUM_CREATE:
            return album_create()
        if self is Permission.ALBUM_READ:
            return album_read()
        if self is Permission.ALBUM_UPDATE:
            return album_update()
        if self is Permission.ALBUM_DELETE:
            return album_delete()
        if self is Permission.ALBUM_STATISTICS:
            return album_statistics()
        if self is Permission.ALBUM_SHARE:
            return album_share()
        if self is Permission.ALBUM_DOWNLOAD:
            return album_download()
        if self is Permission.ALBUM_ASSET_CREATE:
            return album_asset_create()
        if self is Permission.ALBUM_ASSET_DELETE:
            return album_asset_delete()
        if self is Permission.ALBUM_USER_CREATE:
            return album_user_create()
        if self is Permission.ALBUM_USER_UPDATE:
            return album_user_update()
        if self is Permission.ALBUM_USER_DELETE:
            return album_user_delete()
        if self is Permission.AUTH_CHANGE_PASSWORD:
            return auth_change_password()
        if self is Permission.AUTH_DEVICE_DELETE:
            return auth_device_delete()
        if self is Permission.ARCHIVE_READ:
            return archive_read()
        if self is Permission.BACKUP_LIST:
            return backup_list()
        if self is Permission.BACKUP_DOWNLOAD:
            return backup_download()
        if self is Permission.BACKUP_UPLOAD:
            return backup_upload()
        if self is Permission.BACKUP_DELETE:
            return backup_delete()
        if self is Permission.CLUSTER_GROUP_READ:
            return cluster_group_read()
        if self is Permission.CLUSTER_GROUP_LEAVE:
            return cluster_group_leave()
        if self is Permission.CLUSTER_GROUP_REQUEST_CREATE:
            return cluster_group_request_create()
        if self is Permission.CLUSTER_GROUP_REQUEST_READ:
            return cluster_group_request_read()
        if self is Permission.CLUSTER_GROUP_REQUEST_DELETE:
            return cluster_group_request_delete()
        if self is Permission.ADMIN_CONFIG_READ:
            return admin_config_read()
        if self is Permission.ADMIN_CONFIG_UPDATE:
            return admin_config_update()
        if self is Permission.USER_CONFIG_READ:
            return user_config_read()
        if self is Permission.DUPLICATE_READ:
            return duplicate_read()
        if self is Permission.DUPLICATE_DELETE:
            return duplicate_delete()
        if self is Permission.FACE_CREATE:
            return face_create()
        if self is Permission.FACE_READ:
            return face_read()
        if self is Permission.FACE_UPDATE:
            return face_update()
        if self is Permission.FACE_DELETE:
            return face_delete()
        if self is Permission.FOLDER_READ:
            return folder_read()
        if self is Permission.JOB_CREATE:
            return job_create()
        if self is Permission.JOB_READ:
            return job_read()
        if self is Permission.LIBRARY_CREATE:
            return library_create()
        if self is Permission.LIBRARY_READ:
            return library_read()
        if self is Permission.LIBRARY_UPDATE:
            return library_update()
        if self is Permission.LIBRARY_DELETE:
            return library_delete()
        if self is Permission.LIBRARY_STATISTICS:
            return library_statistics()
        if self is Permission.TIMELINE_READ:
            return timeline_read()
        if self is Permission.TIMELINE_DOWNLOAD:
            return timeline_download()
        if self is Permission.MAINTENANCE:
            return maintenance()
        if self is Permission.MAP_READ:
            return map_read()
        if self is Permission.MAP_SEARCH:
            return map_search()
        if self is Permission.MEMORY_CREATE:
            return memory_create()
        if self is Permission.MEMORY_READ:
            return memory_read()
        if self is Permission.MEMORY_UPDATE:
            return memory_update()
        if self is Permission.MEMORY_DELETE:
            return memory_delete()
        if self is Permission.MEMORY_STATISTICS:
            return memory_statistics()
        if self is Permission.MEMORY_ASSET_CREATE:
            return memory_asset_create()
        if self is Permission.MEMORY_ASSET_DELETE:
            return memory_asset_delete()
        if self is Permission.NOTIFICATION_CREATE:
            return notification_create()
        if self is Permission.NOTIFICATION_READ:
            return notification_read()
        if self is Permission.NOTIFICATION_UPDATE:
            return notification_update()
        if self is Permission.NOTIFICATION_DELETE:
            return notification_delete()
        if self is Permission.PARTNER_CREATE:
            return partner_create()
        if self is Permission.PARTNER_READ:
            return partner_read()
        if self is Permission.PARTNER_UPDATE:
            return partner_update()
        if self is Permission.PARTNER_DELETE:
            return partner_delete()
        if self is Permission.PERSON_CREATE:
            return person_create()
        if self is Permission.PERSON_READ:
            return person_read()
        if self is Permission.PERSON_UPDATE:
            return person_update()
        if self is Permission.PERSON_DELETE:
            return person_delete()
        if self is Permission.PERSON_STATISTICS:
            return person_statistics()
        if self is Permission.PERSON_MERGE:
            return person_merge()
        if self is Permission.PERSON_REASSIGN:
            return person_reassign()
        if self is Permission.PIN_CODE_CREATE:
            return pin_code_create()
        if self is Permission.PIN_CODE_UPDATE:
            return pin_code_update()
        if self is Permission.PIN_CODE_DELETE:
            return pin_code_delete()
        if self is Permission.PLUGIN_CREATE:
            return plugin_create()
        if self is Permission.PLUGIN_READ:
            return plugin_read()
        if self is Permission.PLUGIN_UPDATE:
            return plugin_update()
        if self is Permission.PLUGIN_DELETE:
            return plugin_delete()
        if self is Permission.SERVER_ABOUT:
            return server_about()
        if self is Permission.SERVER_APK_LINKS:
            return server_apk_links()
        if self is Permission.SERVER_STORAGE:
            return server_storage()
        if self is Permission.SERVER_STATISTICS:
            return server_statistics()
        if self is Permission.SERVER_VERSION_CHECK:
            return server_version_check()
        if self is Permission.SERVER_LICENSE_READ:
            return server_license_read()
        if self is Permission.SERVER_LICENSE_UPDATE:
            return server_license_update()
        if self is Permission.SERVER_LICENSE_DELETE:
            return server_license_delete()
        if self is Permission.SESSION_CREATE:
            return session_create()
        if self is Permission.SESSION_READ:
            return session_read()
        if self is Permission.SESSION_UPDATE:
            return session_update()
        if self is Permission.SESSION_DELETE:
            return session_delete()
        if self is Permission.SESSION_LOCK:
            return session_lock()
        if self is Permission.SHARED_LINK_CREATE:
            return shared_link_create()
        if self is Permission.SHARED_LINK_READ:
            return shared_link_read()
        if self is Permission.SHARED_LINK_UPDATE:
            return shared_link_update()
        if self is Permission.SHARED_LINK_DELETE:
            return shared_link_delete()
        if self is Permission.STACK_CREATE:
            return stack_create()
        if self is Permission.STACK_READ:
            return stack_read()
        if self is Permission.STACK_UPDATE:
            return stack_update()
        if self is Permission.STACK_DELETE:
            return stack_delete()
        if self is Permission.SYNC_STREAM:
            return sync_stream()
        if self is Permission.SYNC_CHECKPOINT_READ:
            return sync_checkpoint_read()
        if self is Permission.SYNC_CHECKPOINT_UPDATE:
            return sync_checkpoint_update()
        if self is Permission.SYNC_CHECKPOINT_DELETE:
            return sync_checkpoint_delete()
        if self is Permission.SYSTEM_CONFIG_READ:
            return system_config_read()
        if self is Permission.SYSTEM_CONFIG_UPDATE:
            return system_config_update()
        if self is Permission.SYSTEM_METADATA_READ:
            return system_metadata_read()
        if self is Permission.SYSTEM_METADATA_UPDATE:
            return system_metadata_update()
        if self is Permission.TAG_CREATE:
            return tag_create()
        if self is Permission.TAG_READ:
            return tag_read()
        if self is Permission.TAG_UPDATE:
            return tag_update()
        if self is Permission.TAG_DELETE:
            return tag_delete()
        if self is Permission.TAG_ASSET:
            return tag_asset()
        if self is Permission.USER_READ:
            return user_read()
        if self is Permission.USER_UPDATE:
            return user_update()
        if self is Permission.USER_LICENSE_CREATE:
            return user_license_create()
        if self is Permission.USER_LICENSE_READ:
            return user_license_read()
        if self is Permission.USER_LICENSE_UPDATE:
            return user_license_update()
        if self is Permission.USER_LICENSE_DELETE:
            return user_license_delete()
        if self is Permission.USER_ONBOARDING_READ:
            return user_onboarding_read()
        if self is Permission.USER_ONBOARDING_UPDATE:
            return user_onboarding_update()
        if self is Permission.USER_ONBOARDING_DELETE:
            return user_onboarding_delete()
        if self is Permission.USER_PREFERENCE_READ:
            return user_preference_read()
        if self is Permission.USER_PREFERENCE_UPDATE:
            return user_preference_update()
        if self is Permission.USER_PROFILE_IMAGE_CREATE:
            return user_profile_image_create()
        if self is Permission.USER_PROFILE_IMAGE_READ:
            return user_profile_image_read()
        if self is Permission.USER_PROFILE_IMAGE_UPDATE:
            return user_profile_image_update()
        if self is Permission.USER_PROFILE_IMAGE_DELETE:
            return user_profile_image_delete()
        if self is Permission.QUEUE_READ:
            return queue_read()
        if self is Permission.QUEUE_UPDATE:
            return queue_update()
        if self is Permission.QUEUE_JOB_CREATE:
            return queue_job_create()
        if self is Permission.QUEUE_JOB_READ:
            return queue_job_read()
        if self is Permission.QUEUE_JOB_UPDATE:
            return queue_job_update()
        if self is Permission.QUEUE_JOB_DELETE:
            return queue_job_delete()
        if self is Permission.WORKFLOW_CREATE:
            return workflow_create()
        if self is Permission.WORKFLOW_READ:
            return workflow_read()
        if self is Permission.WORKFLOW_UPDATE:
            return workflow_update()
        if self is Permission.WORKFLOW_DELETE:
            return workflow_delete()
        if self is Permission.WORKFLOW_LOGS:
            return workflow_logs()
        if self is Permission.ADMIN_USER_CREATE:
            return admin_user_create()
        if self is Permission.ADMIN_USER_READ:
            return admin_user_read()
        if self is Permission.ADMIN_USER_UPDATE:
            return admin_user_update()
        if self is Permission.ADMIN_USER_DELETE:
            return admin_user_delete()
        if self is Permission.ADMIN_SESSION_READ:
            return admin_session_read()
        if self is Permission.ADMIN_AUTH_UNLINK_ALL:
            return admin_auth_unlink_all()
