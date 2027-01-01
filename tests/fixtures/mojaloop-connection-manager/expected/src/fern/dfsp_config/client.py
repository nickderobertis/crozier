

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dfsp import Dfsp
from ..types.dfsp_update import DfspUpdate
from ..types.dfsps_connectivity_status_response import DfspsConnectivityStatusResponse
from ..types.object_created_response import ObjectCreatedResponse
from .raw_client import AsyncRawDfspConfigClient, RawDfspConfigClient


OMIT = typing.cast(typing.Any, ...)


class DfspConfigClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDfspConfigClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDfspConfigClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDfspConfigClient
        """
        return self._raw_client

    def get_dfs_ps(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Dfsp]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Dfsp]
            List of DFSPs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_config.get_dfs_ps()
        """
        _response = self._raw_client.get_dfs_ps(request_options=request_options)
        return _response.data

    def create_dfsp(
        self,
        *,
        dfsp_id: str,
        name: str,
        monetary_zone_id: typing.Optional[str] = OMIT,
        fxp_currencies: typing.Optional[typing.Sequence[str]] = OMIT,
        is_proxy: typing.Optional[bool] = OMIT,
        security_group: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObjectCreatedResponse:
        """
        Creates an entry to store DFSP related info

        Returns the newly created object's id

        Parameters
        ----------
        dfsp_id : str
            DFSP identifier on Hub

        name : str
            Informal name

        monetary_zone_id : typing.Optional[str]
            The monetary Zone

        fxp_currencies : typing.Optional[typing.Sequence[str]]
            List of FX currencies

        is_proxy : typing.Optional[bool]
            Proxy flag

        security_group : typing.Optional[str]
            OAuth role/group owner

        email : typing.Optional[str]
            DFSP operator email address for sending invitation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObjectCreatedResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_config.create_dfsp(
            dfsp_id="DFSP1",
            name="DFSP 1",
            monetary_zone_id="EUR",
        )
        """
        _response = self._raw_client.create_dfsp(
            dfsp_id=dfsp_id,
            name=name,
            monetary_zone_id=monetary_zone_id,
            fxp_currencies=fxp_currencies,
            is_proxy=is_proxy,
            security_group=security_group,
            email=email,
            request_options=request_options,
        )
        return _response.data

    def handle_get_dfsps_states_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DfspsConnectivityStatusResponse:
        """
        Returns connectivity status including ping status and state status information for all DFSPs.
        Combines data from dfsps table (pingStatus, lastUpdatedPingStatusAt) with dfsp_states_status table.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DfspsConnectivityStatusResponse
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_config.handle_get_dfsps_states_status()
        """
        _response = self._raw_client.handle_get_dfsps_states_status(request_options=request_options)
        return _response.data

    def update_dfsp(
        self,
        dfsp_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        monetary_zone_id: typing.Optional[str] = OMIT,
        is_proxy: typing.Optional[bool] = OMIT,
        security_group: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DfspUpdate:
        """
        Updates DFSP related info

        Parameters
        ----------
        dfsp_id : str
            ID of dfsp

        name : typing.Optional[str]
            Informal name

        monetary_zone_id : typing.Optional[str]
            The monetary Zone

        is_proxy : typing.Optional[bool]
            Proxy flag

        security_group : typing.Optional[str]
            DFSP Security group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DfspUpdate
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_config.update_dfsp(
            dfsp_id="dfspId",
            name="DFSP 1",
            monetary_zone_id="EUR",
        )
        """
        _response = self._raw_client.update_dfsp(
            dfsp_id,
            name=name,
            monetary_zone_id=monetary_zone_id,
            is_proxy=is_proxy,
            security_group=security_group,
            request_options=request_options,
        )
        return _response.data


class AsyncDfspConfigClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDfspConfigClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDfspConfigClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDfspConfigClient
        """
        return self._raw_client

    async def get_dfs_ps(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Dfsp]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Dfsp]
            List of DFSPs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_config.get_dfs_ps()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfs_ps(request_options=request_options)
        return _response.data

    async def create_dfsp(
        self,
        *,
        dfsp_id: str,
        name: str,
        monetary_zone_id: typing.Optional[str] = OMIT,
        fxp_currencies: typing.Optional[typing.Sequence[str]] = OMIT,
        is_proxy: typing.Optional[bool] = OMIT,
        security_group: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObjectCreatedResponse:
        """
        Creates an entry to store DFSP related info

        Returns the newly created object's id

        Parameters
        ----------
        dfsp_id : str
            DFSP identifier on Hub

        name : str
            Informal name

        monetary_zone_id : typing.Optional[str]
            The monetary Zone

        fxp_currencies : typing.Optional[typing.Sequence[str]]
            List of FX currencies

        is_proxy : typing.Optional[bool]
            Proxy flag

        security_group : typing.Optional[str]
            OAuth role/group owner

        email : typing.Optional[str]
            DFSP operator email address for sending invitation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObjectCreatedResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_config.create_dfsp(
                dfsp_id="DFSP1",
                name="DFSP 1",
                monetary_zone_id="EUR",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dfsp(
            dfsp_id=dfsp_id,
            name=name,
            monetary_zone_id=monetary_zone_id,
            fxp_currencies=fxp_currencies,
            is_proxy=is_proxy,
            security_group=security_group,
            email=email,
            request_options=request_options,
        )
        return _response.data

    async def handle_get_dfsps_states_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DfspsConnectivityStatusResponse:
        """
        Returns connectivity status including ping status and state status information for all DFSPs.
        Combines data from dfsps table (pingStatus, lastUpdatedPingStatusAt) with dfsp_states_status table.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DfspsConnectivityStatusResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_config.handle_get_dfsps_states_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.handle_get_dfsps_states_status(request_options=request_options)
        return _response.data

    async def update_dfsp(
        self,
        dfsp_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        monetary_zone_id: typing.Optional[str] = OMIT,
        is_proxy: typing.Optional[bool] = OMIT,
        security_group: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DfspUpdate:
        """
        Updates DFSP related info

        Parameters
        ----------
        dfsp_id : str
            ID of dfsp

        name : typing.Optional[str]
            Informal name

        monetary_zone_id : typing.Optional[str]
            The monetary Zone

        is_proxy : typing.Optional[bool]
            Proxy flag

        security_group : typing.Optional[str]
            DFSP Security group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DfspUpdate
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_config.update_dfsp(
                dfsp_id="dfspId",
                name="DFSP 1",
                monetary_zone_id="EUR",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_dfsp(
            dfsp_id,
            name=name,
            monetary_zone_id=monetary_zone_id,
            is_proxy=is_proxy,
            security_group=security_group,
            request_options=request_options,
        )
        return _response.data
