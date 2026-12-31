

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawUpdaterClient, RawUpdaterClient
from .types.get_api_v2updater_config_response import GetApiV2UpdaterConfigResponse
from .types.get_api_v2updater_state_response import GetApiV2UpdaterStateResponse
from .types.put_api_v2updater_config_request_update_provider import PutApiV2UpdaterConfigRequestUpdateProvider
from .types.put_api_v2updater_request_action import PutApiV2UpdaterRequestAction


OMIT = typing.cast(typing.Any, ...)


class UpdaterClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUpdaterClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUpdaterClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUpdaterClient
        """
        return self._raw_client

    def get_updater_state(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2UpdaterStateResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2UpdaterStateResponse
            The Updaters current state.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.updater.get_updater_state()
        """
        _response = self._raw_client.get_updater_state(request_options=request_options)
        return _response.data

    def request_and_execute_an_update_of_valetudo(
        self,
        *,
        action: typing.Optional[PutApiV2UpdaterRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Please do keep in mind that this is a potentially dangerous operation.

        Parameters
        ----------
        action : typing.Optional[PutApiV2UpdaterRequestAction]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.updater.request_and_execute_an_update_of_valetudo()
        """
        _response = self._raw_client.request_and_execute_an_update_of_valetudo(
            action=action, request_options=request_options
        )
        return _response.data

    def get_updater_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2UpdaterConfigResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2UpdaterConfigResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.updater.get_updater_configuration()
        """
        _response = self._raw_client.get_updater_configuration(request_options=request_options)
        return _response.data

    def update_updater_configuration(
        self,
        *,
        update_provider: typing.Optional[PutApiV2UpdaterConfigRequestUpdateProvider] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        update_provider : typing.Optional[PutApiV2UpdaterConfigRequestUpdateProvider]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.updater import PutApiV2UpdaterConfigRequestUpdateProvider

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.updater.update_updater_configuration(
            update_provider=PutApiV2UpdaterConfigRequestUpdateProvider.GITHUB,
        )
        """
        _response = self._raw_client.update_updater_configuration(
            update_provider=update_provider, request_options=request_options
        )
        return _response.data


class AsyncUpdaterClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUpdaterClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUpdaterClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUpdaterClient
        """
        return self._raw_client

    async def get_updater_state(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2UpdaterStateResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2UpdaterStateResponse
            The Updaters current state.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.updater.get_updater_state()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_updater_state(request_options=request_options)
        return _response.data

    async def request_and_execute_an_update_of_valetudo(
        self,
        *,
        action: typing.Optional[PutApiV2UpdaterRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Please do keep in mind that this is a potentially dangerous operation.

        Parameters
        ----------
        action : typing.Optional[PutApiV2UpdaterRequestAction]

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.updater.request_and_execute_an_update_of_valetudo()


        asyncio.run(main())
        """
        _response = await self._raw_client.request_and_execute_an_update_of_valetudo(
            action=action, request_options=request_options
        )
        return _response.data

    async def get_updater_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2UpdaterConfigResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2UpdaterConfigResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.updater.get_updater_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_updater_configuration(request_options=request_options)
        return _response.data

    async def update_updater_configuration(
        self,
        *,
        update_provider: typing.Optional[PutApiV2UpdaterConfigRequestUpdateProvider] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        update_provider : typing.Optional[PutApiV2UpdaterConfigRequestUpdateProvider]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.updater import PutApiV2UpdaterConfigRequestUpdateProvider

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.updater.update_updater_configuration(
                update_provider=PutApiV2UpdaterConfigRequestUpdateProvider.GITHUB,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_updater_configuration(
            update_provider=update_provider, request_options=request_options
        )
        return _response.data
