

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.identity_mapping_request_list_response import IdentityMappingRequestListResponse
from ..types.identity_mapping_response import IdentityMappingResponse
from .raw_client import AsyncRawIdentityMappingsClient, RawIdentityMappingsClient


OMIT = typing.cast(typing.Any, ...)


class IdentityMappingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawIdentityMappingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawIdentityMappingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawIdentityMappingsClient
        """
        return self._raw_client

    def ankole_web_identity_mapping_request_controller_create_mapping(
        self,
        *,
        external_id: str,
        principal_uid: str,
        provider: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdentityMappingResponse:
        """
        Parameters
        ----------
        external_id : str

        principal_uid : str

        provider : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityMappingResponse
            Bound identity

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.identity_mappings.ankole_web_identity_mapping_request_controller_create_mapping(
            external_id="external_id",
            principal_uid="principal_uid",
            provider="provider",
        )
        """
        _response = self._raw_client.ankole_web_identity_mapping_request_controller_create_mapping(
            external_id=external_id, principal_uid=principal_uid, provider=provider, request_options=request_options
        )
        return _response.data

    def ankole_web_identity_mapping_request_controller_bind(
        self, id: str, *, principal_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityMappingResponse:
        """
        Parameters
        ----------
        id : str


        principal_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityMappingResponse
            Bound identity

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.identity_mappings.ankole_web_identity_mapping_request_controller_bind(
            id="id",
            principal_uid="principal_uid",
        )
        """
        _response = self._raw_client.ankole_web_identity_mapping_request_controller_bind(
            id, principal_uid=principal_uid, request_options=request_options
        )
        return _response.data

    def ankole_web_identity_mapping_request_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityMappingRequestListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityMappingRequestListResponse
            Pending mapping requests

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.identity_mappings.ankole_web_identity_mapping_request_controller_index()
        """
        _response = self._raw_client.ankole_web_identity_mapping_request_controller_index(
            request_options=request_options
        )
        return _response.data

    def ankole_web_identity_mapping_request_controller_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityMappingRequestListResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityMappingRequestListResponse
            Dismissed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.identity_mappings.ankole_web_identity_mapping_request_controller_delete(
            id="id",
        )
        """
        _response = self._raw_client.ankole_web_identity_mapping_request_controller_delete(
            id, request_options=request_options
        )
        return _response.data


class AsyncIdentityMappingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawIdentityMappingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawIdentityMappingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawIdentityMappingsClient
        """
        return self._raw_client

    async def ankole_web_identity_mapping_request_controller_create_mapping(
        self,
        *,
        external_id: str,
        principal_uid: str,
        provider: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdentityMappingResponse:
        """
        Parameters
        ----------
        external_id : str

        principal_uid : str

        provider : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityMappingResponse
            Bound identity

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.identity_mappings.ankole_web_identity_mapping_request_controller_create_mapping(
                external_id="external_id",
                principal_uid="principal_uid",
                provider="provider",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_identity_mapping_request_controller_create_mapping(
            external_id=external_id, principal_uid=principal_uid, provider=provider, request_options=request_options
        )
        return _response.data

    async def ankole_web_identity_mapping_request_controller_bind(
        self, id: str, *, principal_uid: str, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityMappingResponse:
        """
        Parameters
        ----------
        id : str


        principal_uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityMappingResponse
            Bound identity

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.identity_mappings.ankole_web_identity_mapping_request_controller_bind(
                id="id",
                principal_uid="principal_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_identity_mapping_request_controller_bind(
            id, principal_uid=principal_uid, request_options=request_options
        )
        return _response.data

    async def ankole_web_identity_mapping_request_controller_index(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityMappingRequestListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityMappingRequestListResponse
            Pending mapping requests

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.identity_mappings.ankole_web_identity_mapping_request_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_identity_mapping_request_controller_index(
            request_options=request_options
        )
        return _response.data

    async def ankole_web_identity_mapping_request_controller_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IdentityMappingRequestListResponse:
        """
        Parameters
        ----------
        id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdentityMappingRequestListResponse
            Dismissed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.identity_mappings.ankole_web_identity_mapping_request_controller_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_identity_mapping_request_controller_delete(
            id, request_options=request_options
        )
        return _response.data
