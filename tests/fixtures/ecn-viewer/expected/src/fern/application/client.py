

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.application_create_response import ApplicationCreateResponse
from ..types.application_get_response import ApplicationGetResponse
from ..types.application_list_response import ApplicationListResponse
from .raw_client import AsyncRawApplicationClient, RawApplicationClient


OMIT = typing.cast(typing.Any, ...)


class ApplicationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApplicationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApplicationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApplicationClient
        """
        return self._raw_client

    def list_application(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApplicationListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application.list_application()
        """
        _response = self._raw_client.list_application(request_options=request_options)
        return _response.data

    def list_system_application(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application.list_system_application()
        """
        _response = self._raw_client.list_system_application(request_options=request_options)
        return _response.data

    def get_application(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationGetResponse:
        """
        Parameters
        ----------
        name : str
            Application name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationGetResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application.get_application(
            name="name",
        )
        """
        _response = self._raw_client.get_application(name, request_options=request_options)
        return _response.data

    def delete_system_application(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Application name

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
        client.application.delete_system_application(
            name="name",
        )
        """
        _response = self._raw_client.delete_system_application(name, request_options=request_options)
        return _response.data

    def create_application_yaml(
        self, *, application: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationCreateResponse:
        """
        Parameters
        ----------
        application : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationCreateResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application.create_application_yaml()
        """
        _response = self._raw_client.create_application_yaml(application=application, request_options=request_options)
        return _response.data

    def delete_application(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Application name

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
        client.application.delete_application(
            name="name",
        )
        """
        _response = self._raw_client.delete_application(name, request_options=request_options)
        return _response.data

    def patch_application(
        self,
        name_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_activated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name_path_param : str
            Application name

        name : typing.Optional[str]

        description : typing.Optional[str]

        is_activated : typing.Optional[bool]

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
        client.application.patch_application(
            name_path_param="name",
        )
        """
        _response = self._raw_client.patch_application(
            name_path_param,
            name=name,
            description=description,
            is_activated=is_activated,
            request_options=request_options,
        )
        return _response.data

    def update_application_yaml(
        self,
        name: str,
        *,
        application: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Application name

        application : typing.Optional[core.File]
            See core.File for more documentation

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
        client.application.update_application_yaml(
            name="name",
        )
        """
        _response = self._raw_client.update_application_yaml(
            name, application=application, request_options=request_options
        )
        return _response.data


class AsyncApplicationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApplicationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApplicationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApplicationClient
        """
        return self._raw_client

    async def list_application(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application.list_application()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_application(request_options=request_options)
        return _response.data

    async def list_system_application(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application.list_system_application()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_system_application(request_options=request_options)
        return _response.data

    async def get_application(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationGetResponse:
        """
        Parameters
        ----------
        name : str
            Application name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationGetResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application.get_application(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_application(name, request_options=request_options)
        return _response.data

    async def delete_system_application(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Application name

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
            await client.application.delete_system_application(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_system_application(name, request_options=request_options)
        return _response.data

    async def create_application_yaml(
        self, *, application: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationCreateResponse:
        """
        Parameters
        ----------
        application : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationCreateResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application.create_application_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_application_yaml(
            application=application, request_options=request_options
        )
        return _response.data

    async def delete_application(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Application name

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
            await client.application.delete_application(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_application(name, request_options=request_options)
        return _response.data

    async def patch_application(
        self,
        name_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_activated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name_path_param : str
            Application name

        name : typing.Optional[str]

        description : typing.Optional[str]

        is_activated : typing.Optional[bool]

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
            await client.application.patch_application(
                name_path_param="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_application(
            name_path_param,
            name=name,
            description=description,
            is_activated=is_activated,
            request_options=request_options,
        )
        return _response.data

    async def update_application_yaml(
        self,
        name: str,
        *,
        application: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Application name

        application : typing.Optional[core.File]
            See core.File for more documentation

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
            await client.application.update_application_yaml(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_application_yaml(
            name, application=application, request_options=request_options
        )
        return _response.data
