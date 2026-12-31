

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response import ApiResponse
from ..types.filesystem_config import FilesystemConfig
from ..types.folder_quota_scan import FolderQuotaScan
from ..types.quota_scan import QuotaScan
from ..types.user_filters import UserFilters
from ..types.virtual_folder import VirtualFolder
from .raw_client import AsyncRawQuotaClient, RawQuotaClient
from .types.folder_quota_update_usage_deprecated_request_mode import FolderQuotaUpdateUsageDeprecatedRequestMode
from .types.folder_quota_update_usage_request_mode import FolderQuotaUpdateUsageRequestMode
from .types.user_quota_update_usage_deprecated_request_mode import UserQuotaUpdateUsageDeprecatedRequestMode
from .types.user_quota_update_usage_request_mode import UserQuotaUpdateUsageRequestMode


OMIT = typing.cast(typing.Any, ...)


class QuotaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawQuotaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawQuotaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawQuotaClient
        """
        return self._raw_client

    def get_users_quota_scans(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[QuotaScan]:
        """
        Returns the active user quota scans

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[QuotaScan]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.get_users_quota_scans()
        """
        _response = self._raw_client.get_users_quota_scans(request_options=request_options)
        return _response.data

    def start_user_quota_scan(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponse:
        """
        Starts a new quota scan for the given user. A quota scan updates the number of files and their total size for the specified user and the virtual folders, if any, included in his quota

        Parameters
        ----------
        username : str
            the username

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.start_user_quota_scan(
            username="username",
        )
        """
        _response = self._raw_client.start_user_quota_scan(username, request_options=request_options)
        return _response.data

    def user_quota_update_usage(
        self,
        username: str,
        *,
        mode: typing.Optional[UserQuotaUpdateUsageRequestMode] = None,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Sets the current used quota limits for the given user

        Parameters
        ----------
        username : str
            the username

        mode : typing.Optional[UserQuotaUpdateUsageRequestMode]
            the update mode specifies if the given quota usage values should be added or replace the current ones

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.user_quota_update_usage(
            username="username",
        )
        """
        _response = self._raw_client.user_quota_update_usage(
            username,
            mode=mode,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            request_options=request_options,
        )
        return _response.data

    def get_folders_quota_scans(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FolderQuotaScan]:
        """
        Returns the active folder quota scans

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FolderQuotaScan]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.get_folders_quota_scans()
        """
        _response = self._raw_client.get_folders_quota_scans(request_options=request_options)
        return _response.data

    def start_folder_quota_scan(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponse:
        """
        Starts a new quota scan for the given folder. A quota scan update the number of files and their total size for the specified folder

        Parameters
        ----------
        name : str
            folder name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.start_folder_quota_scan(
            name="name",
        )
        """
        _response = self._raw_client.start_folder_quota_scan(name, request_options=request_options)
        return _response.data

    def folder_quota_update_usage(
        self,
        name: str,
        *,
        mode: typing.Optional[FolderQuotaUpdateUsageRequestMode] = None,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Sets the current used quota limits for the given folder

        Parameters
        ----------
        name : str
            folder name

        mode : typing.Optional[FolderQuotaUpdateUsageRequestMode]
            the update mode specifies if the given quota usage values should be added or replace the current ones

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.folder_quota_update_usage(
            name="name",
        )
        """
        _response = self._raw_client.folder_quota_update_usage(
            name,
            mode=mode,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            request_options=request_options,
        )
        return _response.data

    def get_users_quota_scans_deprecated(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[QuotaScan]:
        """
        Deprecated, please use '/quotas/users/scans' instead

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[QuotaScan]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.get_users_quota_scans_deprecated()
        """
        _response = self._raw_client.get_users_quota_scans_deprecated(request_options=request_options)
        return _response.data

    def start_user_quota_scan_deprecated(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        status: typing.Optional[int] = OMIT,
        username: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        expiration_date: typing.Optional[int] = OMIT,
        password: typing.Optional[str] = OMIT,
        public_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        home_dir: typing.Optional[str] = OMIT,
        virtual_folders: typing.Optional[typing.Sequence[VirtualFolder]] = OMIT,
        uid: typing.Optional[int] = OMIT,
        gid: typing.Optional[int] = OMIT,
        max_sessions: typing.Optional[int] = OMIT,
        quota_size: typing.Optional[int] = OMIT,
        quota_files: typing.Optional[int] = OMIT,
        permissions: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        last_quota_update: typing.Optional[int] = OMIT,
        upload_bandwidth: typing.Optional[int] = OMIT,
        download_bandwidth: typing.Optional[int] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        last_login: typing.Optional[int] = OMIT,
        filters: typing.Optional[UserFilters] = OMIT,
        filesystem: typing.Optional[FilesystemConfig] = OMIT,
        additional_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Deprecated, please use '/quotas/users/{username}/scan' instead

        Parameters
        ----------
        id : typing.Optional[int]

        status : typing.Optional[int]
            status:
              * `0` user is disabled, login is not allowed
              * `1` user is enabled

        username : typing.Optional[str]
            username is unique

        email : typing.Optional[str]

        description : typing.Optional[str]
            optional description, for example the user full name

        expiration_date : typing.Optional[int]
            expiration date as unix timestamp in milliseconds. An expired account cannot login. 0 means no expiration

        password : typing.Optional[str]
            password or public key/SSH user certificate are mandatory. If the password has no known hashing algo prefix it will be stored, by default, using bcrypt, argon2id is supported too. You can send a password hashed as bcrypt ($2a$ prefix), argon2id, pbkdf2 or unix crypt and it will be stored as is. For security reasons this field is omitted when you search/get users

        public_keys : typing.Optional[typing.Sequence[str]]
            Public keys in OpenSSH format. A password or at least one public key/SSH user certificate are mandatory.

        home_dir : typing.Optional[str]
            path to the user home directory. The user cannot upload or download files outside this directory. SFTPGo tries to automatically create this folder if missing. Must be an absolute path

        virtual_folders : typing.Optional[typing.Sequence[VirtualFolder]]
            mapping between virtual SFTPGo paths and filesystem paths outside the user home directory. Supported for local filesystem only. If one or more of the specified folders are not inside the dataprovider they will be automatically created. You have to create the folder on the filesystem yourself

        uid : typing.Optional[int]
            if you run SFTPGo as root user, the created files and directories will be assigned to this uid. 0 means no change, the owner will be the user that runs SFTPGo. Ignored on windows

        gid : typing.Optional[int]
            if you run SFTPGo as root user, the created files and directories will be assigned to this gid. 0 means no change, the group will be the one of the user that runs SFTPGo. Ignored on windows

        max_sessions : typing.Optional[int]
            Limit the sessions that a user can open. 0 means unlimited

        quota_size : typing.Optional[int]
            Quota as size in bytes. 0 menas unlimited. Please note that quota is updated if files are added/removed via SFTPGo otherwise a quota scan or a manual quota update is needed

        quota_files : typing.Optional[int]
            Quota as number of files. 0 menas unlimited. Please note that quota is updated if files are added/removed via SFTPGo otherwise a quota scan or a manual quota update is needed

        permissions : typing.Optional[typing.Dict[str, typing.Any]]

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        last_quota_update : typing.Optional[int]
            Last quota update as unix timestamp in milliseconds

        upload_bandwidth : typing.Optional[int]
            Maximum upload bandwidth as KB/s, 0 means unlimited

        download_bandwidth : typing.Optional[int]
            Maximum download bandwidth as KB/s, 0 means unlimited

        created_at : typing.Optional[int]
            creation time as unix timestamp in milliseconds. It will be 0 for users created before v2.2.0

        updated_at : typing.Optional[int]
            last update time as unix timestamp in milliseconds

        last_login : typing.Optional[int]
            Last user login as unix timestamp in milliseconds. It is saved at most once every 10 minutes

        filters : typing.Optional[UserFilters]

        filesystem : typing.Optional[FilesystemConfig]

        additional_info : typing.Optional[str]
            Free form text field for external systems

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.start_user_quota_scan_deprecated()
        """
        _response = self._raw_client.start_user_quota_scan_deprecated(
            id=id,
            status=status,
            username=username,
            email=email,
            description=description,
            expiration_date=expiration_date,
            password=password,
            public_keys=public_keys,
            home_dir=home_dir,
            virtual_folders=virtual_folders,
            uid=uid,
            gid=gid,
            max_sessions=max_sessions,
            quota_size=quota_size,
            quota_files=quota_files,
            permissions=permissions,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            last_quota_update=last_quota_update,
            upload_bandwidth=upload_bandwidth,
            download_bandwidth=download_bandwidth,
            created_at=created_at,
            updated_at=updated_at,
            last_login=last_login,
            filters=filters,
            filesystem=filesystem,
            additional_info=additional_info,
            request_options=request_options,
        )
        return _response.data

    def user_quota_update_usage_deprecated(
        self,
        *,
        mode: typing.Optional[UserQuotaUpdateUsageDeprecatedRequestMode] = None,
        id: typing.Optional[int] = OMIT,
        status: typing.Optional[int] = OMIT,
        username: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        expiration_date: typing.Optional[int] = OMIT,
        password: typing.Optional[str] = OMIT,
        public_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        home_dir: typing.Optional[str] = OMIT,
        virtual_folders: typing.Optional[typing.Sequence[VirtualFolder]] = OMIT,
        uid: typing.Optional[int] = OMIT,
        gid: typing.Optional[int] = OMIT,
        max_sessions: typing.Optional[int] = OMIT,
        quota_size: typing.Optional[int] = OMIT,
        quota_files: typing.Optional[int] = OMIT,
        permissions: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        last_quota_update: typing.Optional[int] = OMIT,
        upload_bandwidth: typing.Optional[int] = OMIT,
        download_bandwidth: typing.Optional[int] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        last_login: typing.Optional[int] = OMIT,
        filters: typing.Optional[UserFilters] = OMIT,
        filesystem: typing.Optional[FilesystemConfig] = OMIT,
        additional_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Deprecated, please use '/quotas/users/{username}/usage' instead

        Parameters
        ----------
        mode : typing.Optional[UserQuotaUpdateUsageDeprecatedRequestMode]
            the update mode specifies if the given quota usage values should be added or replace the current ones

        id : typing.Optional[int]

        status : typing.Optional[int]
            status:
              * `0` user is disabled, login is not allowed
              * `1` user is enabled

        username : typing.Optional[str]
            username is unique

        email : typing.Optional[str]

        description : typing.Optional[str]
            optional description, for example the user full name

        expiration_date : typing.Optional[int]
            expiration date as unix timestamp in milliseconds. An expired account cannot login. 0 means no expiration

        password : typing.Optional[str]
            password or public key/SSH user certificate are mandatory. If the password has no known hashing algo prefix it will be stored, by default, using bcrypt, argon2id is supported too. You can send a password hashed as bcrypt ($2a$ prefix), argon2id, pbkdf2 or unix crypt and it will be stored as is. For security reasons this field is omitted when you search/get users

        public_keys : typing.Optional[typing.Sequence[str]]
            Public keys in OpenSSH format. A password or at least one public key/SSH user certificate are mandatory.

        home_dir : typing.Optional[str]
            path to the user home directory. The user cannot upload or download files outside this directory. SFTPGo tries to automatically create this folder if missing. Must be an absolute path

        virtual_folders : typing.Optional[typing.Sequence[VirtualFolder]]
            mapping between virtual SFTPGo paths and filesystem paths outside the user home directory. Supported for local filesystem only. If one or more of the specified folders are not inside the dataprovider they will be automatically created. You have to create the folder on the filesystem yourself

        uid : typing.Optional[int]
            if you run SFTPGo as root user, the created files and directories will be assigned to this uid. 0 means no change, the owner will be the user that runs SFTPGo. Ignored on windows

        gid : typing.Optional[int]
            if you run SFTPGo as root user, the created files and directories will be assigned to this gid. 0 means no change, the group will be the one of the user that runs SFTPGo. Ignored on windows

        max_sessions : typing.Optional[int]
            Limit the sessions that a user can open. 0 means unlimited

        quota_size : typing.Optional[int]
            Quota as size in bytes. 0 menas unlimited. Please note that quota is updated if files are added/removed via SFTPGo otherwise a quota scan or a manual quota update is needed

        quota_files : typing.Optional[int]
            Quota as number of files. 0 menas unlimited. Please note that quota is updated if files are added/removed via SFTPGo otherwise a quota scan or a manual quota update is needed

        permissions : typing.Optional[typing.Dict[str, typing.Any]]

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        last_quota_update : typing.Optional[int]
            Last quota update as unix timestamp in milliseconds

        upload_bandwidth : typing.Optional[int]
            Maximum upload bandwidth as KB/s, 0 means unlimited

        download_bandwidth : typing.Optional[int]
            Maximum download bandwidth as KB/s, 0 means unlimited

        created_at : typing.Optional[int]
            creation time as unix timestamp in milliseconds. It will be 0 for users created before v2.2.0

        updated_at : typing.Optional[int]
            last update time as unix timestamp in milliseconds

        last_login : typing.Optional[int]
            Last user login as unix timestamp in milliseconds. It is saved at most once every 10 minutes

        filters : typing.Optional[UserFilters]

        filesystem : typing.Optional[FilesystemConfig]

        additional_info : typing.Optional[str]
            Free form text field for external systems

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.user_quota_update_usage_deprecated()
        """
        _response = self._raw_client.user_quota_update_usage_deprecated(
            mode=mode,
            id=id,
            status=status,
            username=username,
            email=email,
            description=description,
            expiration_date=expiration_date,
            password=password,
            public_keys=public_keys,
            home_dir=home_dir,
            virtual_folders=virtual_folders,
            uid=uid,
            gid=gid,
            max_sessions=max_sessions,
            quota_size=quota_size,
            quota_files=quota_files,
            permissions=permissions,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            last_quota_update=last_quota_update,
            upload_bandwidth=upload_bandwidth,
            download_bandwidth=download_bandwidth,
            created_at=created_at,
            updated_at=updated_at,
            last_login=last_login,
            filters=filters,
            filesystem=filesystem,
            additional_info=additional_info,
            request_options=request_options,
        )
        return _response.data

    def folder_quota_update_usage_deprecated(
        self,
        *,
        mode: typing.Optional[FolderQuotaUpdateUsageDeprecatedRequestMode] = None,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        mapped_path: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        last_quota_update: typing.Optional[int] = OMIT,
        users: typing.Optional[typing.Sequence[str]] = OMIT,
        filesystem: typing.Optional[FilesystemConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Deprecated, please use '/quotas/folders/{name}/usage' instead

        Parameters
        ----------
        mode : typing.Optional[FolderQuotaUpdateUsageDeprecatedRequestMode]
            the update mode specifies if the given quota usage values should be added or replace the current ones

        id : typing.Optional[int]

        name : typing.Optional[str]
            unique name for this virtual folder

        mapped_path : typing.Optional[str]
            absolute filesystem path to use as virtual folder

        description : typing.Optional[str]
            optional description

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        last_quota_update : typing.Optional[int]
            Last quota update as unix timestamp in milliseconds

        users : typing.Optional[typing.Sequence[str]]
            list of usernames associated with this virtual folder

        filesystem : typing.Optional[FilesystemConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.folder_quota_update_usage_deprecated()
        """
        _response = self._raw_client.folder_quota_update_usage_deprecated(
            mode=mode,
            id=id,
            name=name,
            mapped_path=mapped_path,
            description=description,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            last_quota_update=last_quota_update,
            users=users,
            filesystem=filesystem,
            request_options=request_options,
        )
        return _response.data

    def get_folders_quota_scans_deprecated(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FolderQuotaScan]:
        """
        Deprecated, please use '/quotas/folders/scans' instead

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FolderQuotaScan]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.get_folders_quota_scans_deprecated()
        """
        _response = self._raw_client.get_folders_quota_scans_deprecated(request_options=request_options)
        return _response.data

    def start_folder_quota_scan_deprecated(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        mapped_path: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        last_quota_update: typing.Optional[int] = OMIT,
        users: typing.Optional[typing.Sequence[str]] = OMIT,
        filesystem: typing.Optional[FilesystemConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Deprecated, please use '/quotas/folders/{name}/scan' instead

        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]
            unique name for this virtual folder

        mapped_path : typing.Optional[str]
            absolute filesystem path to use as virtual folder

        description : typing.Optional[str]
            optional description

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        last_quota_update : typing.Optional[int]
            Last quota update as unix timestamp in milliseconds

        users : typing.Optional[typing.Sequence[str]]
            list of usernames associated with this virtual folder

        filesystem : typing.Optional[FilesystemConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.quota.start_folder_quota_scan_deprecated()
        """
        _response = self._raw_client.start_folder_quota_scan_deprecated(
            id=id,
            name=name,
            mapped_path=mapped_path,
            description=description,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            last_quota_update=last_quota_update,
            users=users,
            filesystem=filesystem,
            request_options=request_options,
        )
        return _response.data


class AsyncQuotaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawQuotaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawQuotaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawQuotaClient
        """
        return self._raw_client

    async def get_users_quota_scans(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[QuotaScan]:
        """
        Returns the active user quota scans

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[QuotaScan]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.get_users_quota_scans()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_users_quota_scans(request_options=request_options)
        return _response.data

    async def start_user_quota_scan(
        self, username: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponse:
        """
        Starts a new quota scan for the given user. A quota scan updates the number of files and their total size for the specified user and the virtual folders, if any, included in his quota

        Parameters
        ----------
        username : str
            the username

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.start_user_quota_scan(
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_user_quota_scan(username, request_options=request_options)
        return _response.data

    async def user_quota_update_usage(
        self,
        username: str,
        *,
        mode: typing.Optional[UserQuotaUpdateUsageRequestMode] = None,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Sets the current used quota limits for the given user

        Parameters
        ----------
        username : str
            the username

        mode : typing.Optional[UserQuotaUpdateUsageRequestMode]
            the update mode specifies if the given quota usage values should be added or replace the current ones

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.user_quota_update_usage(
                username="username",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.user_quota_update_usage(
            username,
            mode=mode,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            request_options=request_options,
        )
        return _response.data

    async def get_folders_quota_scans(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FolderQuotaScan]:
        """
        Returns the active folder quota scans

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FolderQuotaScan]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.get_folders_quota_scans()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_folders_quota_scans(request_options=request_options)
        return _response.data

    async def start_folder_quota_scan(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponse:
        """
        Starts a new quota scan for the given folder. A quota scan update the number of files and their total size for the specified folder

        Parameters
        ----------
        name : str
            folder name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.start_folder_quota_scan(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_folder_quota_scan(name, request_options=request_options)
        return _response.data

    async def folder_quota_update_usage(
        self,
        name: str,
        *,
        mode: typing.Optional[FolderQuotaUpdateUsageRequestMode] = None,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Sets the current used quota limits for the given folder

        Parameters
        ----------
        name : str
            folder name

        mode : typing.Optional[FolderQuotaUpdateUsageRequestMode]
            the update mode specifies if the given quota usage values should be added or replace the current ones

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.folder_quota_update_usage(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.folder_quota_update_usage(
            name,
            mode=mode,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            request_options=request_options,
        )
        return _response.data

    async def get_users_quota_scans_deprecated(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[QuotaScan]:
        """
        Deprecated, please use '/quotas/users/scans' instead

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[QuotaScan]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.get_users_quota_scans_deprecated()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_users_quota_scans_deprecated(request_options=request_options)
        return _response.data

    async def start_user_quota_scan_deprecated(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        status: typing.Optional[int] = OMIT,
        username: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        expiration_date: typing.Optional[int] = OMIT,
        password: typing.Optional[str] = OMIT,
        public_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        home_dir: typing.Optional[str] = OMIT,
        virtual_folders: typing.Optional[typing.Sequence[VirtualFolder]] = OMIT,
        uid: typing.Optional[int] = OMIT,
        gid: typing.Optional[int] = OMIT,
        max_sessions: typing.Optional[int] = OMIT,
        quota_size: typing.Optional[int] = OMIT,
        quota_files: typing.Optional[int] = OMIT,
        permissions: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        last_quota_update: typing.Optional[int] = OMIT,
        upload_bandwidth: typing.Optional[int] = OMIT,
        download_bandwidth: typing.Optional[int] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        last_login: typing.Optional[int] = OMIT,
        filters: typing.Optional[UserFilters] = OMIT,
        filesystem: typing.Optional[FilesystemConfig] = OMIT,
        additional_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Deprecated, please use '/quotas/users/{username}/scan' instead

        Parameters
        ----------
        id : typing.Optional[int]

        status : typing.Optional[int]
            status:
              * `0` user is disabled, login is not allowed
              * `1` user is enabled

        username : typing.Optional[str]
            username is unique

        email : typing.Optional[str]

        description : typing.Optional[str]
            optional description, for example the user full name

        expiration_date : typing.Optional[int]
            expiration date as unix timestamp in milliseconds. An expired account cannot login. 0 means no expiration

        password : typing.Optional[str]
            password or public key/SSH user certificate are mandatory. If the password has no known hashing algo prefix it will be stored, by default, using bcrypt, argon2id is supported too. You can send a password hashed as bcrypt ($2a$ prefix), argon2id, pbkdf2 or unix crypt and it will be stored as is. For security reasons this field is omitted when you search/get users

        public_keys : typing.Optional[typing.Sequence[str]]
            Public keys in OpenSSH format. A password or at least one public key/SSH user certificate are mandatory.

        home_dir : typing.Optional[str]
            path to the user home directory. The user cannot upload or download files outside this directory. SFTPGo tries to automatically create this folder if missing. Must be an absolute path

        virtual_folders : typing.Optional[typing.Sequence[VirtualFolder]]
            mapping between virtual SFTPGo paths and filesystem paths outside the user home directory. Supported for local filesystem only. If one or more of the specified folders are not inside the dataprovider they will be automatically created. You have to create the folder on the filesystem yourself

        uid : typing.Optional[int]
            if you run SFTPGo as root user, the created files and directories will be assigned to this uid. 0 means no change, the owner will be the user that runs SFTPGo. Ignored on windows

        gid : typing.Optional[int]
            if you run SFTPGo as root user, the created files and directories will be assigned to this gid. 0 means no change, the group will be the one of the user that runs SFTPGo. Ignored on windows

        max_sessions : typing.Optional[int]
            Limit the sessions that a user can open. 0 means unlimited

        quota_size : typing.Optional[int]
            Quota as size in bytes. 0 menas unlimited. Please note that quota is updated if files are added/removed via SFTPGo otherwise a quota scan or a manual quota update is needed

        quota_files : typing.Optional[int]
            Quota as number of files. 0 menas unlimited. Please note that quota is updated if files are added/removed via SFTPGo otherwise a quota scan or a manual quota update is needed

        permissions : typing.Optional[typing.Dict[str, typing.Any]]

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        last_quota_update : typing.Optional[int]
            Last quota update as unix timestamp in milliseconds

        upload_bandwidth : typing.Optional[int]
            Maximum upload bandwidth as KB/s, 0 means unlimited

        download_bandwidth : typing.Optional[int]
            Maximum download bandwidth as KB/s, 0 means unlimited

        created_at : typing.Optional[int]
            creation time as unix timestamp in milliseconds. It will be 0 for users created before v2.2.0

        updated_at : typing.Optional[int]
            last update time as unix timestamp in milliseconds

        last_login : typing.Optional[int]
            Last user login as unix timestamp in milliseconds. It is saved at most once every 10 minutes

        filters : typing.Optional[UserFilters]

        filesystem : typing.Optional[FilesystemConfig]

        additional_info : typing.Optional[str]
            Free form text field for external systems

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.start_user_quota_scan_deprecated()


        asyncio.run(main())
        """
        _response = await self._raw_client.start_user_quota_scan_deprecated(
            id=id,
            status=status,
            username=username,
            email=email,
            description=description,
            expiration_date=expiration_date,
            password=password,
            public_keys=public_keys,
            home_dir=home_dir,
            virtual_folders=virtual_folders,
            uid=uid,
            gid=gid,
            max_sessions=max_sessions,
            quota_size=quota_size,
            quota_files=quota_files,
            permissions=permissions,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            last_quota_update=last_quota_update,
            upload_bandwidth=upload_bandwidth,
            download_bandwidth=download_bandwidth,
            created_at=created_at,
            updated_at=updated_at,
            last_login=last_login,
            filters=filters,
            filesystem=filesystem,
            additional_info=additional_info,
            request_options=request_options,
        )
        return _response.data

    async def user_quota_update_usage_deprecated(
        self,
        *,
        mode: typing.Optional[UserQuotaUpdateUsageDeprecatedRequestMode] = None,
        id: typing.Optional[int] = OMIT,
        status: typing.Optional[int] = OMIT,
        username: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        expiration_date: typing.Optional[int] = OMIT,
        password: typing.Optional[str] = OMIT,
        public_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        home_dir: typing.Optional[str] = OMIT,
        virtual_folders: typing.Optional[typing.Sequence[VirtualFolder]] = OMIT,
        uid: typing.Optional[int] = OMIT,
        gid: typing.Optional[int] = OMIT,
        max_sessions: typing.Optional[int] = OMIT,
        quota_size: typing.Optional[int] = OMIT,
        quota_files: typing.Optional[int] = OMIT,
        permissions: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        last_quota_update: typing.Optional[int] = OMIT,
        upload_bandwidth: typing.Optional[int] = OMIT,
        download_bandwidth: typing.Optional[int] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        last_login: typing.Optional[int] = OMIT,
        filters: typing.Optional[UserFilters] = OMIT,
        filesystem: typing.Optional[FilesystemConfig] = OMIT,
        additional_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Deprecated, please use '/quotas/users/{username}/usage' instead

        Parameters
        ----------
        mode : typing.Optional[UserQuotaUpdateUsageDeprecatedRequestMode]
            the update mode specifies if the given quota usage values should be added or replace the current ones

        id : typing.Optional[int]

        status : typing.Optional[int]
            status:
              * `0` user is disabled, login is not allowed
              * `1` user is enabled

        username : typing.Optional[str]
            username is unique

        email : typing.Optional[str]

        description : typing.Optional[str]
            optional description, for example the user full name

        expiration_date : typing.Optional[int]
            expiration date as unix timestamp in milliseconds. An expired account cannot login. 0 means no expiration

        password : typing.Optional[str]
            password or public key/SSH user certificate are mandatory. If the password has no known hashing algo prefix it will be stored, by default, using bcrypt, argon2id is supported too. You can send a password hashed as bcrypt ($2a$ prefix), argon2id, pbkdf2 or unix crypt and it will be stored as is. For security reasons this field is omitted when you search/get users

        public_keys : typing.Optional[typing.Sequence[str]]
            Public keys in OpenSSH format. A password or at least one public key/SSH user certificate are mandatory.

        home_dir : typing.Optional[str]
            path to the user home directory. The user cannot upload or download files outside this directory. SFTPGo tries to automatically create this folder if missing. Must be an absolute path

        virtual_folders : typing.Optional[typing.Sequence[VirtualFolder]]
            mapping between virtual SFTPGo paths and filesystem paths outside the user home directory. Supported for local filesystem only. If one or more of the specified folders are not inside the dataprovider they will be automatically created. You have to create the folder on the filesystem yourself

        uid : typing.Optional[int]
            if you run SFTPGo as root user, the created files and directories will be assigned to this uid. 0 means no change, the owner will be the user that runs SFTPGo. Ignored on windows

        gid : typing.Optional[int]
            if you run SFTPGo as root user, the created files and directories will be assigned to this gid. 0 means no change, the group will be the one of the user that runs SFTPGo. Ignored on windows

        max_sessions : typing.Optional[int]
            Limit the sessions that a user can open. 0 means unlimited

        quota_size : typing.Optional[int]
            Quota as size in bytes. 0 menas unlimited. Please note that quota is updated if files are added/removed via SFTPGo otherwise a quota scan or a manual quota update is needed

        quota_files : typing.Optional[int]
            Quota as number of files. 0 menas unlimited. Please note that quota is updated if files are added/removed via SFTPGo otherwise a quota scan or a manual quota update is needed

        permissions : typing.Optional[typing.Dict[str, typing.Any]]

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        last_quota_update : typing.Optional[int]
            Last quota update as unix timestamp in milliseconds

        upload_bandwidth : typing.Optional[int]
            Maximum upload bandwidth as KB/s, 0 means unlimited

        download_bandwidth : typing.Optional[int]
            Maximum download bandwidth as KB/s, 0 means unlimited

        created_at : typing.Optional[int]
            creation time as unix timestamp in milliseconds. It will be 0 for users created before v2.2.0

        updated_at : typing.Optional[int]
            last update time as unix timestamp in milliseconds

        last_login : typing.Optional[int]
            Last user login as unix timestamp in milliseconds. It is saved at most once every 10 minutes

        filters : typing.Optional[UserFilters]

        filesystem : typing.Optional[FilesystemConfig]

        additional_info : typing.Optional[str]
            Free form text field for external systems

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.user_quota_update_usage_deprecated()


        asyncio.run(main())
        """
        _response = await self._raw_client.user_quota_update_usage_deprecated(
            mode=mode,
            id=id,
            status=status,
            username=username,
            email=email,
            description=description,
            expiration_date=expiration_date,
            password=password,
            public_keys=public_keys,
            home_dir=home_dir,
            virtual_folders=virtual_folders,
            uid=uid,
            gid=gid,
            max_sessions=max_sessions,
            quota_size=quota_size,
            quota_files=quota_files,
            permissions=permissions,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            last_quota_update=last_quota_update,
            upload_bandwidth=upload_bandwidth,
            download_bandwidth=download_bandwidth,
            created_at=created_at,
            updated_at=updated_at,
            last_login=last_login,
            filters=filters,
            filesystem=filesystem,
            additional_info=additional_info,
            request_options=request_options,
        )
        return _response.data

    async def folder_quota_update_usage_deprecated(
        self,
        *,
        mode: typing.Optional[FolderQuotaUpdateUsageDeprecatedRequestMode] = None,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        mapped_path: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        last_quota_update: typing.Optional[int] = OMIT,
        users: typing.Optional[typing.Sequence[str]] = OMIT,
        filesystem: typing.Optional[FilesystemConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Deprecated, please use '/quotas/folders/{name}/usage' instead

        Parameters
        ----------
        mode : typing.Optional[FolderQuotaUpdateUsageDeprecatedRequestMode]
            the update mode specifies if the given quota usage values should be added or replace the current ones

        id : typing.Optional[int]

        name : typing.Optional[str]
            unique name for this virtual folder

        mapped_path : typing.Optional[str]
            absolute filesystem path to use as virtual folder

        description : typing.Optional[str]
            optional description

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        last_quota_update : typing.Optional[int]
            Last quota update as unix timestamp in milliseconds

        users : typing.Optional[typing.Sequence[str]]
            list of usernames associated with this virtual folder

        filesystem : typing.Optional[FilesystemConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.folder_quota_update_usage_deprecated()


        asyncio.run(main())
        """
        _response = await self._raw_client.folder_quota_update_usage_deprecated(
            mode=mode,
            id=id,
            name=name,
            mapped_path=mapped_path,
            description=description,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            last_quota_update=last_quota_update,
            users=users,
            filesystem=filesystem,
            request_options=request_options,
        )
        return _response.data

    async def get_folders_quota_scans_deprecated(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FolderQuotaScan]:
        """
        Deprecated, please use '/quotas/folders/scans' instead

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FolderQuotaScan]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.get_folders_quota_scans_deprecated()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_folders_quota_scans_deprecated(request_options=request_options)
        return _response.data

    async def start_folder_quota_scan_deprecated(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        mapped_path: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        used_quota_size: typing.Optional[int] = OMIT,
        used_quota_files: typing.Optional[int] = OMIT,
        last_quota_update: typing.Optional[int] = OMIT,
        users: typing.Optional[typing.Sequence[str]] = OMIT,
        filesystem: typing.Optional[FilesystemConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponse:
        """
        Deprecated, please use '/quotas/folders/{name}/scan' instead

        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]
            unique name for this virtual folder

        mapped_path : typing.Optional[str]
            absolute filesystem path to use as virtual folder

        description : typing.Optional[str]
            optional description

        used_quota_size : typing.Optional[int]

        used_quota_files : typing.Optional[int]

        last_quota_update : typing.Optional[int]
            Last quota update as unix timestamp in milliseconds

        users : typing.Optional[typing.Sequence[str]]
            list of usernames associated with this virtual folder

        filesystem : typing.Optional[FilesystemConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sftpgo_api_key="YOUR_SFTPGO_API_KEY",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.quota.start_folder_quota_scan_deprecated()


        asyncio.run(main())
        """
        _response = await self._raw_client.start_folder_quota_scan_deprecated(
            id=id,
            name=name,
            mapped_path=mapped_path,
            description=description,
            used_quota_size=used_quota_size,
            used_quota_files=used_quota_files,
            last_quota_update=last_quota_update,
            users=users,
            filesystem=filesystem,
            request_options=request_options,
        )
        return _response.data
