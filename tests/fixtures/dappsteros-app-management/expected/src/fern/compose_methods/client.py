

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_response import BaseResponse
from ..types.compose_app import ComposeApp
from .raw_client import AsyncRawComposeMethodsClient, RawComposeMethodsClient
from .types.compose_app_containers_response import ComposeAppContainersResponse
from .types.compose_app_logs_response import ComposeAppLogsResponse
from .types.my_compose_app_list_response import MyComposeAppListResponse
from .types.my_compose_app_response import MyComposeAppResponse
from .types.set_compose_app_status_request_body import SetComposeAppStatusRequestBody


OMIT = typing.cast(typing.Any, ...)


class ComposeMethodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawComposeMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawComposeMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawComposeMethodsClient
        """
        return self._raw_client

    def my_compose_app_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MyComposeAppListResponse:
        """
        TODO - add description

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MyComposeAppListResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.compose_methods.my_compose_app_list()
        """
        _response = self._raw_client.my_compose_app_list(request_options=request_options)
        return _response.data

    def install_compose_app(
        self,
        *,
        request: ComposeApp,
        dry_run: typing.Optional[bool] = None,
        check_port_conflict: typing.Optional[bool] = None,
        uncontrolled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseResponse:
        """
        Install a compose app from the Docker Compose YAML content provided in the request.

        > - The request has to be `content-type: application/yaml` and the body has to follow [Compose Specification](https://compose-spec.io).
        > - When `dry_run=true` is provided in the query string, it only validates the YAML content.

        Parameters
        ----------
        request : ComposeApp

        dry_run : typing.Optional[bool]
            Dry run the request without actually excuting it, useful for validation and testing.

            - `true` - validate only
            - `false` - validate and execute the request

        check_port_conflict : typing.Optional[bool]
            Check if the port of the app conflicts with ports already in use.

            - `true` - check port conflict
            - `false` - skip port conflict check

        uncontrolled : typing.Optional[bool]
            Install the app without any control. the control mean version control, if the app is stable and latest. it is controlled, It will auto update. otherwise it is uncontrolled.

            - `true` - uncontrolled install
            - `false` - normal install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.compose_methods.install_compose_app(
            uncontrolled=False,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.install_compose_app(
            request=request,
            dry_run=dry_run,
            check_port_conflict=check_port_conflict,
            uncontrolled=uncontrolled,
            request_options=request_options,
        )
        return _response.data

    def my_compose_app(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MyComposeAppResponse:
        """
        Accept both `application/json` and `application/yaml` content type for the `Accept` header in the HTTP request.

        If the `Accept` header is set to `application/yaml`, the response will be the interpolated `docker-compose.yml` content that follows [Compose Specification](https://compose-spec.io).

        > The difference between this and `/apps/{id}/compose` is that the compose detail returned has all environment variables interpolated. E.g. `$TZ` will be replaced by actual timezone text.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MyComposeAppResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.compose_methods.my_compose_app(
            id="syncthing",
        )
        """
        _response = self._raw_client.my_compose_app(id, request_options=request_options)
        return _response.data

    def apply_compose_app_settings(
        self,
        id: str,
        *,
        request: ComposeApp,
        dry_run: typing.Optional[bool] = None,
        check_port_conflict: typing.Optional[bool] = None,
        uncontrolled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseResponse:
        """
        Apply settings to a compose app from the Docker Compose YAML content provided in the request.

        > - The request has to be `content-type: application/yaml` and the body has to follow [Compose Specification](https://compose-spec.io).
        > - When `dry_run=true` is provided in the query string, it only validates the YAML content.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request : ComposeApp

        dry_run : typing.Optional[bool]
            Dry run the request without actually excuting it, useful for validation and testing.

            - `true` - validate only
            - `false` - validate and execute the request

        check_port_conflict : typing.Optional[bool]
            Check if the port of the app conflicts with ports already in use.

            - `true` - check port conflict
            - `false` - skip port conflict check

        uncontrolled : typing.Optional[bool]
            Install the app without any control. the control mean version control, if the app is stable and latest. it is controlled, It will auto update. otherwise it is uncontrolled.

            - `true` - uncontrolled install
            - `false` - normal install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.compose_methods.apply_compose_app_settings(
            id="syncthing",
            uncontrolled=False,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.apply_compose_app_settings(
            id,
            request=request,
            dry_run=dry_run,
            check_port_conflict=check_port_conflict,
            uncontrolled=uncontrolled,
            request_options=request_options,
        )
        return _response.data

    def uninstall_compose_app(
        self,
        id: str,
        *,
        delete_config_folder: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseResponse:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        delete_config_folder : typing.Optional[bool]
            Delete the config folder of the app

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.compose_methods.uninstall_compose_app(
            id="syncthing",
        )
        """
        _response = self._raw_client.uninstall_compose_app(
            id, delete_config_folder=delete_config_folder, request_options=request_options
        )
        return _response.data

    def update_compose_app(
        self, id: str, *, force: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        Update a ComposeApp to the latest version of the app in the AppStore.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.compose_methods.update_compose_app(
            id="syncthing",
        )
        """
        _response = self._raw_client.update_compose_app(id, force=force, request_options=request_options)
        return _response.data

    def set_compose_app_status(
        self,
        id: str,
        *,
        request: SetComposeAppStatusRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseResponse:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request : SetComposeAppStatusRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        from fern.compose_methods import SetComposeAppStatusRequestBody

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.compose_methods.set_compose_app_status(
            id="syncthing",
            request=SetComposeAppStatusRequestBody.START,
        )
        """
        _response = self._raw_client.set_compose_app_status(id, request=request, request_options=request_options)
        return _response.data

    def compose_app_containers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComposeAppContainersResponse:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppContainersResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.compose_methods.compose_app_containers(
            id="syncthing",
        )
        """
        _response = self._raw_client.compose_app_containers(id, request_options=request_options)
        return _response.data

    def compose_app_logs(
        self, id: str, *, lines: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ComposeAppLogsResponse:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        lines : typing.Optional[int]
            Number of lines to show from the end of the logs for each compose app.

            - show all logs if `-1`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppLogsResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.compose_methods.compose_app_logs(
            id="syncthing",
        )
        """
        _response = self._raw_client.compose_app_logs(id, lines=lines, request_options=request_options)
        return _response.data

    def check_compose_app_health_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        By default this method simply check if the `port_map` of the compose app returns `200 OK` status code.

        Custom health check procedure will be implemented in the future.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.compose_methods.check_compose_app_health_by_id(
            id="syncthing",
        )
        """
        _response = self._raw_client.check_compose_app_health_by_id(id, request_options=request_options)
        return _response.data


class AsyncComposeMethodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawComposeMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawComposeMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawComposeMethodsClient
        """
        return self._raw_client

    async def my_compose_app_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MyComposeAppListResponse:
        """
        TODO - add description

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MyComposeAppListResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compose_methods.my_compose_app_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.my_compose_app_list(request_options=request_options)
        return _response.data

    async def install_compose_app(
        self,
        *,
        request: ComposeApp,
        dry_run: typing.Optional[bool] = None,
        check_port_conflict: typing.Optional[bool] = None,
        uncontrolled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseResponse:
        """
        Install a compose app from the Docker Compose YAML content provided in the request.

        > - The request has to be `content-type: application/yaml` and the body has to follow [Compose Specification](https://compose-spec.io).
        > - When `dry_run=true` is provided in the query string, it only validates the YAML content.

        Parameters
        ----------
        request : ComposeApp

        dry_run : typing.Optional[bool]
            Dry run the request without actually excuting it, useful for validation and testing.

            - `true` - validate only
            - `false` - validate and execute the request

        check_port_conflict : typing.Optional[bool]
            Check if the port of the app conflicts with ports already in use.

            - `true` - check port conflict
            - `false` - skip port conflict check

        uncontrolled : typing.Optional[bool]
            Install the app without any control. the control mean version control, if the app is stable and latest. it is controlled, It will auto update. otherwise it is uncontrolled.

            - `true` - uncontrolled install
            - `false` - normal install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compose_methods.install_compose_app(
                uncontrolled=False,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.install_compose_app(
            request=request,
            dry_run=dry_run,
            check_port_conflict=check_port_conflict,
            uncontrolled=uncontrolled,
            request_options=request_options,
        )
        return _response.data

    async def my_compose_app(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MyComposeAppResponse:
        """
        Accept both `application/json` and `application/yaml` content type for the `Accept` header in the HTTP request.

        If the `Accept` header is set to `application/yaml`, the response will be the interpolated `docker-compose.yml` content that follows [Compose Specification](https://compose-spec.io).

        > The difference between this and `/apps/{id}/compose` is that the compose detail returned has all environment variables interpolated. E.g. `$TZ` will be replaced by actual timezone text.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MyComposeAppResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compose_methods.my_compose_app(
                id="syncthing",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.my_compose_app(id, request_options=request_options)
        return _response.data

    async def apply_compose_app_settings(
        self,
        id: str,
        *,
        request: ComposeApp,
        dry_run: typing.Optional[bool] = None,
        check_port_conflict: typing.Optional[bool] = None,
        uncontrolled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseResponse:
        """
        Apply settings to a compose app from the Docker Compose YAML content provided in the request.

        > - The request has to be `content-type: application/yaml` and the body has to follow [Compose Specification](https://compose-spec.io).
        > - When `dry_run=true` is provided in the query string, it only validates the YAML content.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request : ComposeApp

        dry_run : typing.Optional[bool]
            Dry run the request without actually excuting it, useful for validation and testing.

            - `true` - validate only
            - `false` - validate and execute the request

        check_port_conflict : typing.Optional[bool]
            Check if the port of the app conflicts with ports already in use.

            - `true` - check port conflict
            - `false` - skip port conflict check

        uncontrolled : typing.Optional[bool]
            Install the app without any control. the control mean version control, if the app is stable and latest. it is controlled, It will auto update. otherwise it is uncontrolled.

            - `true` - uncontrolled install
            - `false` - normal install

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compose_methods.apply_compose_app_settings(
                id="syncthing",
                uncontrolled=False,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_compose_app_settings(
            id,
            request=request,
            dry_run=dry_run,
            check_port_conflict=check_port_conflict,
            uncontrolled=uncontrolled,
            request_options=request_options,
        )
        return _response.data

    async def uninstall_compose_app(
        self,
        id: str,
        *,
        delete_config_folder: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseResponse:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        delete_config_folder : typing.Optional[bool]
            Delete the config folder of the app

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compose_methods.uninstall_compose_app(
                id="syncthing",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.uninstall_compose_app(
            id, delete_config_folder=delete_config_folder, request_options=request_options
        )
        return _response.data

    async def update_compose_app(
        self, id: str, *, force: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        Update a ComposeApp to the latest version of the app in the AppStore.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compose_methods.update_compose_app(
                id="syncthing",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_compose_app(id, force=force, request_options=request_options)
        return _response.data

    async def set_compose_app_status(
        self,
        id: str,
        *,
        request: SetComposeAppStatusRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseResponse:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request : SetComposeAppStatusRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        import asyncio

        from fern.compose_methods import SetComposeAppStatusRequestBody

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compose_methods.set_compose_app_status(
                id="syncthing",
                request=SetComposeAppStatusRequestBody.START,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_compose_app_status(id, request=request, request_options=request_options)
        return _response.data

    async def compose_app_containers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComposeAppContainersResponse:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppContainersResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compose_methods.compose_app_containers(
                id="syncthing",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compose_app_containers(id, request_options=request_options)
        return _response.data

    async def compose_app_logs(
        self, id: str, *, lines: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ComposeAppLogsResponse:
        """
        TODO - add description

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        lines : typing.Optional[int]
            Number of lines to show from the end of the logs for each compose app.

            - show all logs if `-1`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComposeAppLogsResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compose_methods.compose_app_logs(
                id="syncthing",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.compose_app_logs(id, lines=lines, request_options=request_options)
        return _response.data

    async def check_compose_app_health_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseResponse:
        """
        By default this method simply check if the `port_map` of the compose app returns `200 OK` status code.

        Custom health check procedure will be implemented in the future.

        Parameters
        ----------
        id : str
            App ID of a compose app (equivalent to compose project name)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.compose_methods.check_compose_app_health_by_id(
                id="syncthing",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_compose_app_health_by_id(id, request_options=request_options)
        return _response.data
