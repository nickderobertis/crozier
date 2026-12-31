

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.application_template_create_response import ApplicationTemplateCreateResponse
from ..types.application_template_get_response import ApplicationTemplateGetResponse
from ..types.application_template_list_response import ApplicationTemplateListResponse
from .raw_client import AsyncRawApplicationTemplateClient, RawApplicationTemplateClient


OMIT = typing.cast(typing.Any, ...)


class ApplicationTemplateClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApplicationTemplateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApplicationTemplateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApplicationTemplateClient
        """
        return self._raw_client

    def list_application_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationTemplateListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationTemplateListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_template.list_application_templates()
        """
        _response = self._raw_client.list_application_templates(request_options=request_options)
        return _response.data

    def create_application_template_yaml(
        self, *, application: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationTemplateCreateResponse:
        """
        Parameters
        ----------
        application : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationTemplateCreateResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_template.create_application_template_yaml()
        """
        _response = self._raw_client.create_application_template_yaml(
            application=application, request_options=request_options
        )
        return _response.data

    def get_application_template(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationTemplateGetResponse:
        """
        Parameters
        ----------
        name : str
            Application template name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationTemplateGetResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_template.get_application_template(
            name="name",
        )
        """
        _response = self._raw_client.get_application_template(name, request_options=request_options)
        return _response.data

    def delete_application_template(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Application template name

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
        client.application_template.delete_application_template(
            name="name",
        )
        """
        _response = self._raw_client.delete_application_template(name, request_options=request_options)
        return _response.data

    def patch_application_template(
        self,
        name_path_param: str,
        *,
        description: typing.Optional[float] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name_path_param : str
            Application template name

        description : typing.Optional[float]

        name : typing.Optional[str]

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
        client.application_template.patch_application_template(
            name_path_param="name",
        )
        """
        _response = self._raw_client.patch_application_template(
            name_path_param, description=description, name=name, request_options=request_options
        )
        return _response.data

    def update_or_create_application_template_from_yaml(
        self,
        name: str,
        *,
        template: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationTemplateCreateResponse:
        """
        Parameters
        ----------
        name : str
            Application template name

        template : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationTemplateCreateResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_template.update_or_create_application_template_from_yaml(
            name="name",
        )
        """
        _response = self._raw_client.update_or_create_application_template_from_yaml(
            name, template=template, request_options=request_options
        )
        return _response.data


class AsyncApplicationTemplateClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApplicationTemplateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApplicationTemplateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApplicationTemplateClient
        """
        return self._raw_client

    async def list_application_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationTemplateListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationTemplateListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_template.list_application_templates()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_application_templates(request_options=request_options)
        return _response.data

    async def create_application_template_yaml(
        self, *, application: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationTemplateCreateResponse:
        """
        Parameters
        ----------
        application : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationTemplateCreateResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_template.create_application_template_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_application_template_yaml(
            application=application, request_options=request_options
        )
        return _response.data

    async def get_application_template(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationTemplateGetResponse:
        """
        Parameters
        ----------
        name : str
            Application template name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationTemplateGetResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_template.get_application_template(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_application_template(name, request_options=request_options)
        return _response.data

    async def delete_application_template(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        name : str
            Application template name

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
            await client.application_template.delete_application_template(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_application_template(name, request_options=request_options)
        return _response.data

    async def patch_application_template(
        self,
        name_path_param: str,
        *,
        description: typing.Optional[float] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name_path_param : str
            Application template name

        description : typing.Optional[float]

        name : typing.Optional[str]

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
            await client.application_template.patch_application_template(
                name_path_param="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_application_template(
            name_path_param, description=description, name=name, request_options=request_options
        )
        return _response.data

    async def update_or_create_application_template_from_yaml(
        self,
        name: str,
        *,
        template: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationTemplateCreateResponse:
        """
        Parameters
        ----------
        name : str
            Application template name

        template : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationTemplateCreateResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_template.update_or_create_application_template_from_yaml(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_or_create_application_template_from_yaml(
            name, template=template, request_options=request_options
        )
        return _response.data
