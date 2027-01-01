

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.array_of_asset_credentials import ArrayOfAssetCredentials
from ..types.array_of_asset_scripts import ArrayOfAssetScripts
from ..types.array_of_web_apps import ArrayOfWebApps
from ..types.asset_script import AssetScript
from ..types.asset_uid import AssetUid
from ..types.base64data import Base64Data
from ..types.listing_uid import ListingUid
from ..types.operation_user_uid import OperationUserUid
from ..types.script_role import ScriptRole
from ..types.uid import Uid
from ..types.web_app import WebApp
from .raw_client import AsyncRawWebappsClient, RawWebappsClient
from .types.get_asset_credentials_request_sort import GetAssetCredentialsRequestSort
from .types.get_asset_credentials_request_sort_dir import GetAssetCredentialsRequestSortDir
from .types.get_asset_scripts_request_sort import GetAssetScriptsRequestSort
from .types.get_asset_scripts_request_sort_dir import GetAssetScriptsRequestSortDir


OMIT = typing.cast(typing.Any, ...)


class WebappsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWebappsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWebappsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWebappsClient
        """
        return self._raw_client

    def get_asset_scripts(
        self,
        asset_uid: AssetUid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetAssetScriptsRequestSort] = None,
        sort_dir: typing.Optional[GetAssetScriptsRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfAssetScripts:
        """
        Gets all scripts owned by the mobile or web application asset. Returns 409 status if the asset is not of one of these types.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetAssetScriptsRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetAssetScriptsRequestSortDir]
            Direction of sort-order for items in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfAssetScripts
            Paginated scripts for an asset.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webapps.get_asset_scripts(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.get_asset_scripts(
            asset_uid, per_page=per_page, page=page, sort=sort, sort_dir=sort_dir, request_options=request_options
        )
        return _response.data

    def post_asset_script(
        self,
        asset_uid: AssetUid,
        *,
        uid: typing.Optional[Uid] = OMIT,
        name: typing.Optional[str] = OMIT,
        script_role: typing.Optional[ScriptRole] = OMIT,
        script_data: typing.Optional[Base64Data] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetScript:
        """
        Adds a script to a mobile or web application asset. Returns 409 status if the asset is of any other type..

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        uid : typing.Optional[Uid]

        name : typing.Optional[str]
            Must be unique across all scripts owned by an asset.

        script_role : typing.Optional[ScriptRole]

        script_data : typing.Optional[Base64Data]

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
        AssetScript
            An application script.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webapps.post_asset_script(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.post_asset_script(
            asset_uid,
            uid=uid,
            name=name,
            script_role=script_role,
            script_data=script_data,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    def get_asset_credentials(
        self,
        asset_uid: AssetUid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetAssetCredentialsRequestSort] = None,
        sort_dir: typing.Optional[GetAssetCredentialsRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfAssetCredentials:
        """
        Gets all credentials owned by web application asset. Returns 409 status if the asset is not of this type.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetAssetCredentialsRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetAssetCredentialsRequestSortDir]
            Direction of sort-order for items in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfAssetCredentials
            Paginated credentials for an asset.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webapps.get_asset_credentials(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.get_asset_credentials(
            asset_uid, per_page=per_page, page=page, sort=sort, sort_dir=sort_dir, request_options=request_options
        )
        return _response.data

    def get_web_apps(
        self, listing_uid: ListingUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ArrayOfWebApps:
        """
        Gets a list of active webapps with all their HTTPing settings, scope rules, session handling scripts, SRT credentials and credential user UIDs for the given listing. Used to generate input for TarantulaBurp and TarantulaBurpValidator plugins.

        Parameters
        ----------
        listing_uid : ListingUid
            Unique identifier for an listing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfWebApps
            List of web assets with their HTTPing settings, scope rules, session handling scripts, SRT credentials and credential user UIDs. Used to generate input for web scanners like TarantulaBurp and TarantulaBurpValidator.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webapps.get_web_apps(
            listing_uid="listingUid",
        )
        """
        _response = self._raw_client.get_web_apps(listing_uid, request_options=request_options)
        return _response.data

    def get_web_app(self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None) -> WebApp:
        """
        Gets a webapp with all assigned HTTPing settings, scope rules, session handling scripts, SRT credentials and credential user UIDs. Used to generate input for TarantulaBurp and TarantulaBurpValidator plugins.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebApp
            Web asset with its HTTPing settings, scope rules, session handling scripts, SRT credentials and credential user UIDs. Used to generate input for web scanners like TarantulaBurp and TarantulaBurpValidator.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webapps.get_web_app(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.get_web_app(asset_uid, request_options=request_options)
        return _response.data


class AsyncWebappsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWebappsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWebappsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWebappsClient
        """
        return self._raw_client

    async def get_asset_scripts(
        self,
        asset_uid: AssetUid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetAssetScriptsRequestSort] = None,
        sort_dir: typing.Optional[GetAssetScriptsRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfAssetScripts:
        """
        Gets all scripts owned by the mobile or web application asset. Returns 409 status if the asset is not of one of these types.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetAssetScriptsRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetAssetScriptsRequestSortDir]
            Direction of sort-order for items in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfAssetScripts
            Paginated scripts for an asset.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webapps.get_asset_scripts(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_scripts(
            asset_uid, per_page=per_page, page=page, sort=sort, sort_dir=sort_dir, request_options=request_options
        )
        return _response.data

    async def post_asset_script(
        self,
        asset_uid: AssetUid,
        *,
        uid: typing.Optional[Uid] = OMIT,
        name: typing.Optional[str] = OMIT,
        script_role: typing.Optional[ScriptRole] = OMIT,
        script_data: typing.Optional[Base64Data] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetScript:
        """
        Adds a script to a mobile or web application asset. Returns 409 status if the asset is of any other type..

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        uid : typing.Optional[Uid]

        name : typing.Optional[str]
            Must be unique across all scripts owned by an asset.

        script_role : typing.Optional[ScriptRole]

        script_data : typing.Optional[Base64Data]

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
            await client.webapps.post_asset_script(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_asset_script(
            asset_uid,
            uid=uid,
            name=name,
            script_role=script_role,
            script_data=script_data,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    async def get_asset_credentials(
        self,
        asset_uid: AssetUid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetAssetCredentialsRequestSort] = None,
        sort_dir: typing.Optional[GetAssetCredentialsRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfAssetCredentials:
        """
        Gets all credentials owned by web application asset. Returns 409 status if the asset is not of this type.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetAssetCredentialsRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetAssetCredentialsRequestSortDir]
            Direction of sort-order for items in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfAssetCredentials
            Paginated credentials for an asset.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webapps.get_asset_credentials(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_credentials(
            asset_uid, per_page=per_page, page=page, sort=sort, sort_dir=sort_dir, request_options=request_options
        )
        return _response.data

    async def get_web_apps(
        self, listing_uid: ListingUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ArrayOfWebApps:
        """
        Gets a list of active webapps with all their HTTPing settings, scope rules, session handling scripts, SRT credentials and credential user UIDs for the given listing. Used to generate input for TarantulaBurp and TarantulaBurpValidator plugins.

        Parameters
        ----------
        listing_uid : ListingUid
            Unique identifier for an listing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfWebApps
            List of web assets with their HTTPing settings, scope rules, session handling scripts, SRT credentials and credential user UIDs. Used to generate input for web scanners like TarantulaBurp and TarantulaBurpValidator.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webapps.get_web_apps(
                listing_uid="listingUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_web_apps(listing_uid, request_options=request_options)
        return _response.data

    async def get_web_app(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebApp:
        """
        Gets a webapp with all assigned HTTPing settings, scope rules, session handling scripts, SRT credentials and credential user UIDs. Used to generate input for TarantulaBurp and TarantulaBurpValidator plugins.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebApp
            Web asset with its HTTPing settings, scope rules, session handling scripts, SRT credentials and credential user UIDs. Used to generate input for web scanners like TarantulaBurp and TarantulaBurpValidator.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webapps.get_web_app(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_web_app(asset_uid, request_options=request_options)
        return _response.data
