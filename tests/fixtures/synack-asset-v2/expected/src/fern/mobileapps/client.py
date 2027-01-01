

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.array_of_user_role_credentials import ArrayOfUserRoleCredentials
from ..types.array_of_user_roles import ArrayOfUserRoles
from ..types.asset_script import AssetScript
from ..types.asset_uid import AssetUid
from ..types.authentication_strategies import AuthenticationStrategies
from ..types.checker_status import CheckerStatus
from ..types.credential_counts import CredentialCounts
from ..types.credential_uid import CredentialUid
from ..types.listing_uid import ListingUid
from ..types.multi_user_role_credential_update import MultiUserRoleCredentialUpdate
from ..types.operation_user_uid import OperationUserUid
from ..types.organization_uid import OrganizationUid
from ..types.single_or_multi_user_role_credential import SingleOrMultiUserRoleCredential
from ..types.uid import Uid
from ..types.user_role import UserRole
from ..types.user_role_credential_summary import UserRoleCredentialSummary
from ..types.user_role_script import UserRoleScript
from ..types.user_uid import UserUid
from .raw_client import AsyncRawMobileappsClient, RawMobileappsClient
from .types.get_user_role_credentials_request_sort import GetUserRoleCredentialsRequestSort
from .types.get_user_role_credentials_request_sort_dir import GetUserRoleCredentialsRequestSortDir
from .types.get_user_roles_request_sort import GetUserRolesRequestSort
from .types.get_user_roles_request_sort_dir import GetUserRolesRequestSortDir


OMIT = typing.cast(typing.Any, ...)


class MobileappsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMobileappsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMobileappsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMobileappsClient
        """
        return self._raw_client

    def get_asset_script(
        self, script_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssetScript:
        """
        Gets an asset script.

        Parameters
        ----------
        script_uid : Uid
            Unique identifier for an asset script.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetScript
            An application script.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.get_asset_script(
            script_uid="scriptUid",
        )
        """
        _response = self._raw_client.get_asset_script(script_uid, request_options=request_options)
        return _response.data

    def delete_asset_script(self, script_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a script from a asset.

        Parameters
        ----------
        script_uid : Uid
            Unique identifier for an asset script.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.delete_asset_script(
            script_uid="scriptUid",
        )
        """
        _response = self._raw_client.delete_asset_script(script_uid, request_options=request_options)
        return _response.data

    def patch_asset_script(
        self,
        script_uid: Uid,
        *,
        status: typing.Optional[CheckerStatus] = OMIT,
        error: typing.Optional[str] = OMIT,
        image_capture_url: typing.Optional[str] = OMIT,
        last_checked_at: typing.Optional[dt.datetime] = OMIT,
        last_successful_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRoleScript:
        """
        Patch the properties of an asset script.

        Parameters
        ----------
        script_uid : Uid
            Unique identifier for an asset script.

        status : typing.Optional[CheckerStatus]

        error : typing.Optional[str]
            Optional text of error message. Server will unset this property when status is set to any value other than invalid.

        image_capture_url : typing.Optional[str]
            Optional Url to image capture of the script execution.

        last_checked_at : typing.Optional[dt.datetime]
            The most recent date time the script was run.

        last_successful_at : typing.Optional[dt.datetime]
            The most recent date time the script was successfully run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRoleScript
            The current state of a user role script.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.patch_asset_script(
            script_uid="scriptUid",
        )
        """
        _response = self._raw_client.patch_asset_script(
            script_uid,
            status=status,
            error=error,
            image_capture_url=image_capture_url,
            last_checked_at=last_checked_at,
            last_successful_at=last_successful_at,
            request_options=request_options,
        )
        return _response.data

    def get_asset_script_data(
        self, script_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Gets the script data for an asset script.

        Parameters
        ----------
        script_uid : Uid
            Unique identifier for an asset script.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            JSON-representation of the asset script data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.get_asset_script_data(
            script_uid="scriptUid",
        )
        """
        _response = self._raw_client.get_asset_script_data(script_uid, request_options=request_options)
        return _response.data

    def put_application_binary(
        self,
        asset_uid: AssetUid,
        version_: str,
        *,
        if_match: str,
        version: typing.Optional[str] = OMIT,
        download_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Upsert an application binary file or the Url to the binary in the app store.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        version_ : str
            The version of an application.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        version : typing.Optional[str]

        download_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.put_application_binary(
            asset_uid="assetUid",
            version_="version",
            if_match="If-Match",
        )
        """
        _response = self._raw_client.put_application_binary(
            asset_uid,
            version_,
            if_match=if_match,
            version=version,
            download_url=download_url,
            request_options=request_options,
        )
        return _response.data

    def delete_application_binary(
        self, asset_uid: AssetUid, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an application binary.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        version : str
            The version of an application.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.delete_application_binary(
            asset_uid="assetUid",
            version="version",
        )
        """
        _response = self._raw_client.delete_application_binary(asset_uid, version, request_options=request_options)
        return _response.data

    def get_user_roles(
        self,
        asset_uid: AssetUid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetUserRolesRequestSort] = None,
        sort_dir: typing.Optional[GetUserRolesRequestSortDir] = None,
        scannable: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfUserRoles:
        """
        Gets a paginated list of all user roles for a mobile or web application. Returns a 409 status code if the asset is not one of these expected types.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetUserRolesRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetUserRolesRequestSortDir]
            Direction of sort-order for items in the response.

        scannable : typing.Optional[bool]
            Constrains the response to include users roles with a matching value for the scannable property.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfUserRoles
            Paginated user roles for a mobile or web application asset.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.get_user_roles(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.get_user_roles(
            asset_uid,
            per_page=per_page,
            page=page,
            sort=sort,
            sort_dir=sort_dir,
            scannable=scannable,
            request_options=request_options,
        )
        return _response.data

    def post_user_role(
        self,
        asset_uid: AssetUid,
        *,
        uid: typing.Optional[Uid] = OMIT,
        name: typing.Optional[str] = OMIT,
        scannable: typing.Optional[bool] = OMIT,
        authentication_strategies: typing.Optional[AuthenticationStrategies] = OMIT,
        credentials: typing.Optional[typing.Sequence[UserRoleCredentialSummary]] = OMIT,
        credential_counts: typing.Optional[CredentialCounts] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[UserRole]:
        """
        Adds a user role to a mobile or web application asset. Returns a 409 status code if the asset is not one of these expected types.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        uid : typing.Optional[Uid]

        name : typing.Optional[str]
            Unique name for the role with the mobile or web application.

        scannable : typing.Optional[bool]
            Only roles with this property set to true will be scanned by automated scanners.

        authentication_strategies : typing.Optional[AuthenticationStrategies]

        credentials : typing.Optional[typing.Sequence[UserRoleCredentialSummary]]
            Credentials owned by this role.

        credential_counts : typing.Optional[CredentialCounts]

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[UserRole]
            The current state of a user role.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.post_user_role(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.post_user_role(
            asset_uid,
            uid=uid,
            name=name,
            scannable=scannable,
            authentication_strategies=authentication_strategies,
            credentials=credentials,
            credential_counts=credential_counts,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    def get_user_role(self, user_role_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None) -> UserRole:
        """
        Retrieves the properties of the supplied user role.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRole
            The current state of a user role.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.get_user_role(
            user_role_uid="userRoleUid",
        )
        """
        _response = self._raw_client.get_user_role(user_role_uid, request_options=request_options)
        return _response.data

    def delete_user_role(self, user_role_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a user role from a mobile or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.delete_user_role(
            user_role_uid="userRoleUid",
        )
        """
        _response = self._raw_client.delete_user_role(user_role_uid, request_options=request_options)
        return _response.data

    def patch_user_role(
        self,
        user_role_uid: Uid,
        *,
        uid: typing.Optional[Uid] = OMIT,
        name: typing.Optional[str] = OMIT,
        scannable: typing.Optional[bool] = OMIT,
        authentication_strategies: typing.Optional[AuthenticationStrategies] = OMIT,
        credentials: typing.Optional[typing.Sequence[UserRoleCredentialSummary]] = OMIT,
        credential_counts: typing.Optional[CredentialCounts] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRole:
        """
        Patch properties of a user role for a mobile or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        uid : typing.Optional[Uid]

        name : typing.Optional[str]
            Unique name for the role with the mobile or web application.

        scannable : typing.Optional[bool]
            Only roles with this property set to true will be scanned by automated scanners.

        authentication_strategies : typing.Optional[AuthenticationStrategies]

        credentials : typing.Optional[typing.Sequence[UserRoleCredentialSummary]]
            Credentials owned by this role.

        credential_counts : typing.Optional[CredentialCounts]

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRole
            The current state of a user role.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.patch_user_role(
            user_role_uid="userRoleUid",
        )
        """
        _response = self._raw_client.patch_user_role(
            user_role_uid,
            uid=uid,
            name=name,
            scannable=scannable,
            authentication_strategies=authentication_strategies,
            credentials=credentials,
            credential_counts=credential_counts,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    def patch_user_role_script(
        self,
        user_role_uid: Uid,
        script_uid: Uid,
        *,
        status: typing.Optional[CheckerStatus] = OMIT,
        error: typing.Optional[str] = OMIT,
        image_capture_url: typing.Optional[str] = OMIT,
        last_checked_at: typing.Optional[dt.datetime] = OMIT,
        last_successful_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRoleScript:
        """
        Patch properties of a script that's been assigned to user role for a mobile or web application asset.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        script_uid : Uid
            Unique identifier for an asset script.

        status : typing.Optional[CheckerStatus]

        error : typing.Optional[str]
            Optional text of error message. Server will unset this property when status is set to any value other than invalid.

        image_capture_url : typing.Optional[str]
            Optional Url to image capture of the script execution.

        last_checked_at : typing.Optional[dt.datetime]
            The most recent date time the script was run.

        last_successful_at : typing.Optional[dt.datetime]
            The most recent date time the script was successfully run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRoleScript
            The current state of a user role script.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.patch_user_role_script(
            user_role_uid="userRoleUid",
            script_uid="scriptUid",
        )
        """
        _response = self._raw_client.patch_user_role_script(
            user_role_uid,
            script_uid,
            status=status,
            error=error,
            image_capture_url=image_capture_url,
            last_checked_at=last_checked_at,
            last_successful_at=last_successful_at,
            request_options=request_options,
        )
        return _response.data

    def get_user_role_credentials(
        self,
        user_role_uid: Uid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetUserRoleCredentialsRequestSort] = None,
        sort_dir: typing.Optional[GetUserRoleCredentialsRequestSortDir] = None,
        user_uid: typing.Optional[UserUid] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfUserRoleCredentials:
        """
        Gets the paginated credentials owned by the user role.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetUserRoleCredentialsRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetUserRoleCredentialsRequestSortDir]
            Direction of sort-order for items in the response.

        user_uid : typing.Optional[UserUid]
            Restricts the credentials to only those available to the user. This query parameter is ignored if the user is a researcher.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfUserRoleCredentials
            Paginated user role credentials for an organization.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.get_user_role_credentials(
            user_role_uid="userRoleUid",
        )
        """
        _response = self._raw_client.get_user_role_credentials(
            user_role_uid,
            per_page=per_page,
            page=page,
            sort=sort,
            sort_dir=sort_dir,
            user_uid=user_uid,
            request_options=request_options,
        )
        return _response.data

    def post_user_role_credential(
        self,
        user_role_uid: Uid,
        *,
        request: SingleOrMultiUserRoleCredential,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SingleOrMultiUserRoleCredential:
        """
        Add a credential to a user role. Returns 409 Conflict if the credentials do not match the structure of previously created credentials.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        request : SingleOrMultiUserRoleCredential

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleOrMultiUserRoleCredential
            A single user role credential or an array of user role credentials.

        Examples
        --------
        from fern import CheckerStatus, CredentialSharing, FernApi, UserRoleCredential

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.post_user_role_credential(
            user_role_uid="userRoleUid",
            request=UserRoleCredential(
                credential_data="TXkgdm9pY2UgaXMgbXkgcGFzc3dvcmQu",
                status=CheckerStatus.UNCHECKED,
                sharing=CredentialSharing.ONE,
            ),
        )
        """
        _response = self._raw_client.post_user_role_credential(
            user_role_uid, request=request, request_options=request_options
        )
        return _response.data

    def delete_user_role_credentials(
        self,
        user_role_uid: Uid,
        *,
        credential_uid: typing.Optional[typing.Union[CredentialUid, typing.Sequence[CredentialUid]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete every credential belonging to the user role.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        credential_uid : typing.Optional[typing.Union[CredentialUid, typing.Sequence[CredentialUid]]]
            Unique identifier for a credential. If not supplied the request will apply to all credentials the user is authorized to access.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.delete_user_role_credentials(
            user_role_uid="userRoleUid",
        )
        """
        _response = self._raw_client.delete_user_role_credentials(
            user_role_uid, credential_uid=credential_uid, request_options=request_options
        )
        return _response.data

    def patch_user_role_credentials(
        self,
        user_role_uid: Uid,
        *,
        request: MultiUserRoleCredentialUpdate,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfUserRoleCredentials:
        """
        Update the properties of multlipe user role credentials. Returns 409 Conflict when the credential format does not match existing credentials.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        request : MultiUserRoleCredentialUpdate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfUserRoleCredentials
            A single user role credential or an array of user role credentials.

        Examples
        --------
        from fern import FernApi, UserRoleCredentialUpdateMultiItem

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.patch_user_role_credentials(
            user_role_uid="userRoleUid",
            request=[
                UserRoleCredentialUpdateMultiItem(
                    uid="uid",
                )
            ],
        )
        """
        _response = self._raw_client.patch_user_role_credentials(
            user_role_uid, request=request, request_options=request_options
        )
        return _response.data

    def delete_user_role_credential(
        self, credential_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a user role credentialt.

        Parameters
        ----------
        credential_uid : Uid
            Unique identifier for an asset credential.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.delete_user_role_credential(
            credential_uid="credentialUid",
        )
        """
        _response = self._raw_client.delete_user_role_credential(credential_uid, request_options=request_options)
        return _response.data

    def assign_user_role_credentials_to_user(
        self,
        *,
        organization_uid: OrganizationUid,
        listing_uid: ListingUid,
        user_uid: UserUid,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Assign user role credentials to a user for mobile application or web application assets in a listing.

        Parameters
        ----------
        organization_uid : OrganizationUid
            Unique identifier for an organization.

        listing_uid : ListingUid
            Unique identifier for a listing.

        user_uid : UserUid
            Unique identifier for a user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.mobileapps.assign_user_role_credentials_to_user(
            organization_uid="organizationUid",
            listing_uid="listingUid",
            user_uid="userUid",
        )
        """
        _response = self._raw_client.assign_user_role_credentials_to_user(
            organization_uid=organization_uid,
            listing_uid=listing_uid,
            user_uid=user_uid,
            request_options=request_options,
        )
        return _response.data


class AsyncMobileappsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMobileappsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMobileappsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMobileappsClient
        """
        return self._raw_client

    async def get_asset_script(
        self, script_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssetScript:
        """
        Gets an asset script.

        Parameters
        ----------
        script_uid : Uid
            Unique identifier for an asset script.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetScript
            An application script.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.get_asset_script(
                script_uid="scriptUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_script(script_uid, request_options=request_options)
        return _response.data

    async def delete_asset_script(
        self, script_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a script from a asset.

        Parameters
        ----------
        script_uid : Uid
            Unique identifier for an asset script.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.delete_asset_script(
                script_uid="scriptUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_asset_script(script_uid, request_options=request_options)
        return _response.data

    async def patch_asset_script(
        self,
        script_uid: Uid,
        *,
        status: typing.Optional[CheckerStatus] = OMIT,
        error: typing.Optional[str] = OMIT,
        image_capture_url: typing.Optional[str] = OMIT,
        last_checked_at: typing.Optional[dt.datetime] = OMIT,
        last_successful_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRoleScript:
        """
        Patch the properties of an asset script.

        Parameters
        ----------
        script_uid : Uid
            Unique identifier for an asset script.

        status : typing.Optional[CheckerStatus]

        error : typing.Optional[str]
            Optional text of error message. Server will unset this property when status is set to any value other than invalid.

        image_capture_url : typing.Optional[str]
            Optional Url to image capture of the script execution.

        last_checked_at : typing.Optional[dt.datetime]
            The most recent date time the script was run.

        last_successful_at : typing.Optional[dt.datetime]
            The most recent date time the script was successfully run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRoleScript
            The current state of a user role script.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.patch_asset_script(
                script_uid="scriptUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_asset_script(
            script_uid,
            status=status,
            error=error,
            image_capture_url=image_capture_url,
            last_checked_at=last_checked_at,
            last_successful_at=last_successful_at,
            request_options=request_options,
        )
        return _response.data

    async def get_asset_script_data(
        self, script_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Gets the script data for an asset script.

        Parameters
        ----------
        script_uid : Uid
            Unique identifier for an asset script.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            JSON-representation of the asset script data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.get_asset_script_data(
                script_uid="scriptUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_script_data(script_uid, request_options=request_options)
        return _response.data

    async def put_application_binary(
        self,
        asset_uid: AssetUid,
        version_: str,
        *,
        if_match: str,
        version: typing.Optional[str] = OMIT,
        download_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Upsert an application binary file or the Url to the binary in the app store.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        version_ : str
            The version of an application.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        version : typing.Optional[str]

        download_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.put_application_binary(
                asset_uid="assetUid",
                version_="version",
                if_match="If-Match",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_application_binary(
            asset_uid,
            version_,
            if_match=if_match,
            version=version,
            download_url=download_url,
            request_options=request_options,
        )
        return _response.data

    async def delete_application_binary(
        self, asset_uid: AssetUid, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an application binary.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        version : str
            The version of an application.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.delete_application_binary(
                asset_uid="assetUid",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_application_binary(
            asset_uid, version, request_options=request_options
        )
        return _response.data

    async def get_user_roles(
        self,
        asset_uid: AssetUid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetUserRolesRequestSort] = None,
        sort_dir: typing.Optional[GetUserRolesRequestSortDir] = None,
        scannable: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfUserRoles:
        """
        Gets a paginated list of all user roles for a mobile or web application. Returns a 409 status code if the asset is not one of these expected types.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetUserRolesRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetUserRolesRequestSortDir]
            Direction of sort-order for items in the response.

        scannable : typing.Optional[bool]
            Constrains the response to include users roles with a matching value for the scannable property.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfUserRoles
            Paginated user roles for a mobile or web application asset.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.get_user_roles(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_roles(
            asset_uid,
            per_page=per_page,
            page=page,
            sort=sort,
            sort_dir=sort_dir,
            scannable=scannable,
            request_options=request_options,
        )
        return _response.data

    async def post_user_role(
        self,
        asset_uid: AssetUid,
        *,
        uid: typing.Optional[Uid] = OMIT,
        name: typing.Optional[str] = OMIT,
        scannable: typing.Optional[bool] = OMIT,
        authentication_strategies: typing.Optional[AuthenticationStrategies] = OMIT,
        credentials: typing.Optional[typing.Sequence[UserRoleCredentialSummary]] = OMIT,
        credential_counts: typing.Optional[CredentialCounts] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[UserRole]:
        """
        Adds a user role to a mobile or web application asset. Returns a 409 status code if the asset is not one of these expected types.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        uid : typing.Optional[Uid]

        name : typing.Optional[str]
            Unique name for the role with the mobile or web application.

        scannable : typing.Optional[bool]
            Only roles with this property set to true will be scanned by automated scanners.

        authentication_strategies : typing.Optional[AuthenticationStrategies]

        credentials : typing.Optional[typing.Sequence[UserRoleCredentialSummary]]
            Credentials owned by this role.

        credential_counts : typing.Optional[CredentialCounts]

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[UserRole]
            The current state of a user role.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.post_user_role(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_user_role(
            asset_uid,
            uid=uid,
            name=name,
            scannable=scannable,
            authentication_strategies=authentication_strategies,
            credentials=credentials,
            credential_counts=credential_counts,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    async def get_user_role(
        self, user_role_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserRole:
        """
        Retrieves the properties of the supplied user role.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRole
            The current state of a user role.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.get_user_role(
                user_role_uid="userRoleUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_role(user_role_uid, request_options=request_options)
        return _response.data

    async def delete_user_role(
        self, user_role_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a user role from a mobile or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.delete_user_role(
                user_role_uid="userRoleUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_role(user_role_uid, request_options=request_options)
        return _response.data

    async def patch_user_role(
        self,
        user_role_uid: Uid,
        *,
        uid: typing.Optional[Uid] = OMIT,
        name: typing.Optional[str] = OMIT,
        scannable: typing.Optional[bool] = OMIT,
        authentication_strategies: typing.Optional[AuthenticationStrategies] = OMIT,
        credentials: typing.Optional[typing.Sequence[UserRoleCredentialSummary]] = OMIT,
        credential_counts: typing.Optional[CredentialCounts] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRole:
        """
        Patch properties of a user role for a mobile or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        uid : typing.Optional[Uid]

        name : typing.Optional[str]
            Unique name for the role with the mobile or web application.

        scannable : typing.Optional[bool]
            Only roles with this property set to true will be scanned by automated scanners.

        authentication_strategies : typing.Optional[AuthenticationStrategies]

        credentials : typing.Optional[typing.Sequence[UserRoleCredentialSummary]]
            Credentials owned by this role.

        credential_counts : typing.Optional[CredentialCounts]

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRole
            The current state of a user role.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.patch_user_role(
                user_role_uid="userRoleUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_user_role(
            user_role_uid,
            uid=uid,
            name=name,
            scannable=scannable,
            authentication_strategies=authentication_strategies,
            credentials=credentials,
            credential_counts=credential_counts,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    async def patch_user_role_script(
        self,
        user_role_uid: Uid,
        script_uid: Uid,
        *,
        status: typing.Optional[CheckerStatus] = OMIT,
        error: typing.Optional[str] = OMIT,
        image_capture_url: typing.Optional[str] = OMIT,
        last_checked_at: typing.Optional[dt.datetime] = OMIT,
        last_successful_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRoleScript:
        """
        Patch properties of a script that's been assigned to user role for a mobile or web application asset.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        script_uid : Uid
            Unique identifier for an asset script.

        status : typing.Optional[CheckerStatus]

        error : typing.Optional[str]
            Optional text of error message. Server will unset this property when status is set to any value other than invalid.

        image_capture_url : typing.Optional[str]
            Optional Url to image capture of the script execution.

        last_checked_at : typing.Optional[dt.datetime]
            The most recent date time the script was run.

        last_successful_at : typing.Optional[dt.datetime]
            The most recent date time the script was successfully run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRoleScript
            The current state of a user role script.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.patch_user_role_script(
                user_role_uid="userRoleUid",
                script_uid="scriptUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_user_role_script(
            user_role_uid,
            script_uid,
            status=status,
            error=error,
            image_capture_url=image_capture_url,
            last_checked_at=last_checked_at,
            last_successful_at=last_successful_at,
            request_options=request_options,
        )
        return _response.data

    async def get_user_role_credentials(
        self,
        user_role_uid: Uid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetUserRoleCredentialsRequestSort] = None,
        sort_dir: typing.Optional[GetUserRoleCredentialsRequestSortDir] = None,
        user_uid: typing.Optional[UserUid] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfUserRoleCredentials:
        """
        Gets the paginated credentials owned by the user role.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetUserRoleCredentialsRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetUserRoleCredentialsRequestSortDir]
            Direction of sort-order for items in the response.

        user_uid : typing.Optional[UserUid]
            Restricts the credentials to only those available to the user. This query parameter is ignored if the user is a researcher.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfUserRoleCredentials
            Paginated user role credentials for an organization.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.get_user_role_credentials(
                user_role_uid="userRoleUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_role_credentials(
            user_role_uid,
            per_page=per_page,
            page=page,
            sort=sort,
            sort_dir=sort_dir,
            user_uid=user_uid,
            request_options=request_options,
        )
        return _response.data

    async def post_user_role_credential(
        self,
        user_role_uid: Uid,
        *,
        request: SingleOrMultiUserRoleCredential,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SingleOrMultiUserRoleCredential:
        """
        Add a credential to a user role. Returns 409 Conflict if the credentials do not match the structure of previously created credentials.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        request : SingleOrMultiUserRoleCredential

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleOrMultiUserRoleCredential
            A single user role credential or an array of user role credentials.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            CheckerStatus,
            CredentialSharing,
            UserRoleCredential,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.post_user_role_credential(
                user_role_uid="userRoleUid",
                request=UserRoleCredential(
                    credential_data="TXkgdm9pY2UgaXMgbXkgcGFzc3dvcmQu",
                    status=CheckerStatus.UNCHECKED,
                    sharing=CredentialSharing.ONE,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_user_role_credential(
            user_role_uid, request=request, request_options=request_options
        )
        return _response.data

    async def delete_user_role_credentials(
        self,
        user_role_uid: Uid,
        *,
        credential_uid: typing.Optional[typing.Union[CredentialUid, typing.Sequence[CredentialUid]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete every credential belonging to the user role.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        credential_uid : typing.Optional[typing.Union[CredentialUid, typing.Sequence[CredentialUid]]]
            Unique identifier for a credential. If not supplied the request will apply to all credentials the user is authorized to access.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.delete_user_role_credentials(
                user_role_uid="userRoleUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_role_credentials(
            user_role_uid, credential_uid=credential_uid, request_options=request_options
        )
        return _response.data

    async def patch_user_role_credentials(
        self,
        user_role_uid: Uid,
        *,
        request: MultiUserRoleCredentialUpdate,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfUserRoleCredentials:
        """
        Update the properties of multlipe user role credentials. Returns 409 Conflict when the credential format does not match existing credentials.

        Parameters
        ----------
        user_role_uid : Uid
            Unique identifier for an asset user role.

        request : MultiUserRoleCredentialUpdate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfUserRoleCredentials
            A single user role credential or an array of user role credentials.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UserRoleCredentialUpdateMultiItem

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.patch_user_role_credentials(
                user_role_uid="userRoleUid",
                request=[
                    UserRoleCredentialUpdateMultiItem(
                        uid="uid",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_user_role_credentials(
            user_role_uid, request=request, request_options=request_options
        )
        return _response.data

    async def delete_user_role_credential(
        self, credential_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a user role credentialt.

        Parameters
        ----------
        credential_uid : Uid
            Unique identifier for an asset credential.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.delete_user_role_credential(
                credential_uid="credentialUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_role_credential(credential_uid, request_options=request_options)
        return _response.data

    async def assign_user_role_credentials_to_user(
        self,
        *,
        organization_uid: OrganizationUid,
        listing_uid: ListingUid,
        user_uid: UserUid,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Assign user role credentials to a user for mobile application or web application assets in a listing.

        Parameters
        ----------
        organization_uid : OrganizationUid
            Unique identifier for an organization.

        listing_uid : ListingUid
            Unique identifier for a listing.

        user_uid : UserUid
            Unique identifier for a user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.mobileapps.assign_user_role_credentials_to_user(
                organization_uid="organizationUid",
                listing_uid="listingUid",
                user_uid="userUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.assign_user_role_credentials_to_user(
            organization_uid=organization_uid,
            listing_uid=listing_uid,
            user_uid=user_uid,
            request_options=request_options,
        )
        return _response.data
