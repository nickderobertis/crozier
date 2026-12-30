

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deleted_object import DeletedObject
from ..types.redirect_ur_ls_list_all_response import RedirectUrLsListAllResponse
from ..types.redirect_url import RedirectUrl
from .raw_client import AsyncRawRedirectUrLsClient, RawRedirectUrLsClient


OMIT = typing.cast(typing.Any, ...)


class RedirectUrLsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRedirectUrLsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRedirectUrLsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRedirectUrLsClient
        """
        return self._raw_client

    def redirect_ur_ls_list_all(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RedirectUrLsListAllResponse:
        """
        Lists all whitelisted redirect_urls for the instance

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RedirectUrLsListAllResponse
            List of Redirect URLs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.redirect_ur_ls.redirect_ur_ls_list_all()
        """
        _response = self._raw_client.redirect_ur_ls_list_all(request_options=request_options)
        return _response.data

    def redirect_ur_ls_create_new_url(
        self, *, url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> RedirectUrl:
        """
        Create a redirect URL

        Parameters
        ----------
        url : typing.Optional[str]
            The full url value prefixed with `https://` or a custom scheme e.g. `"https://my-app.com/oauth-callback"` or `"my-app://oauth-callback"`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RedirectUrl
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.redirect_ur_ls.redirect_ur_ls_create_new_url()
        """
        _response = self._raw_client.redirect_ur_ls_create_new_url(url=url, request_options=request_options)
        return _response.data

    def redirect_ur_ls_get_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RedirectUrl:
        """
        Retrieve the details of the redirect URL with the given ID

        Parameters
        ----------
        id : str
            The ID of the redirect URL

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RedirectUrl
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.redirect_ur_ls.redirect_ur_ls_get_by_id(
            id="id",
        )
        """
        _response = self._raw_client.redirect_ur_ls_get_by_id(id, request_options=request_options)
        return _response.data

    def redirect_ur_ls_remove_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Remove the selected redirect URL from the whitelist of the instance

        Parameters
        ----------
        id : str
            The ID of the redirect URL

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedObject
            Deleted Object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.redirect_ur_ls.redirect_ur_ls_remove_by_id(
            id="id",
        )
        """
        _response = self._raw_client.redirect_ur_ls_remove_by_id(id, request_options=request_options)
        return _response.data


class AsyncRedirectUrLsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRedirectUrLsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRedirectUrLsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRedirectUrLsClient
        """
        return self._raw_client

    async def redirect_ur_ls_list_all(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RedirectUrLsListAllResponse:
        """
        Lists all whitelisted redirect_urls for the instance

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RedirectUrLsListAllResponse
            List of Redirect URLs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.redirect_ur_ls.redirect_ur_ls_list_all()


        asyncio.run(main())
        """
        _response = await self._raw_client.redirect_ur_ls_list_all(request_options=request_options)
        return _response.data

    async def redirect_ur_ls_create_new_url(
        self, *, url: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> RedirectUrl:
        """
        Create a redirect URL

        Parameters
        ----------
        url : typing.Optional[str]
            The full url value prefixed with `https://` or a custom scheme e.g. `"https://my-app.com/oauth-callback"` or `"my-app://oauth-callback"`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RedirectUrl
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.redirect_ur_ls.redirect_ur_ls_create_new_url()


        asyncio.run(main())
        """
        _response = await self._raw_client.redirect_ur_ls_create_new_url(url=url, request_options=request_options)
        return _response.data

    async def redirect_ur_ls_get_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RedirectUrl:
        """
        Retrieve the details of the redirect URL with the given ID

        Parameters
        ----------
        id : str
            The ID of the redirect URL

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RedirectUrl
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.redirect_ur_ls.redirect_ur_ls_get_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.redirect_ur_ls_get_by_id(id, request_options=request_options)
        return _response.data

    async def redirect_ur_ls_remove_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Remove the selected redirect URL from the whitelist of the instance

        Parameters
        ----------
        id : str
            The ID of the redirect URL

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedObject
            Deleted Object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.redirect_ur_ls.redirect_ur_ls_remove_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.redirect_ur_ls_remove_by_id(id, request_options=request_options)
        return _response.data
