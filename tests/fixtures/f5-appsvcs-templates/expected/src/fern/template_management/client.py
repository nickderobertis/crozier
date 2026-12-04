

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.fast_response200 import FastResponse200
from ..types.template import Template
from ..types.template_name_list import TemplateNameList
from ..types.template_set import TemplateSet
from ..types.template_set_list import TemplateSetList
from .raw_client import AsyncRawTemplateManagementClient, RawTemplateManagementClient
from .types.post_fast_template_sets_request import PostFastTemplateSetsRequest
from .types.put_fast_template_sets_request import PutFastTemplateSetsRequest


OMIT = typing.cast(typing.Any, ...)


class TemplateManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTemplateManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTemplateManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTemplateManagementClient
        """
        return self._raw_client

    def get_fast_templates(self, *, request_options: typing.Optional[RequestOptions] = None) -> TemplateNameList:
        """
        List all installed Templates.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateNameList
            An array of Template names.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.template_management.get_fast_templates()
        """
        _response = self._raw_client.get_fast_templates(request_options=request_options)
        return _response.data

    def get_fast_template_by_set_and_template_name(
        self, set_name: str, template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Template:
        """
        Get the Template by Template name and Template Set name.

        Parameters
        ----------
        set_name : str
            The name of Template Set the Template belongs to.

        template_name : str
            The name of the Template to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            A Template object.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.template_management.get_fast_template_by_set_and_template_name(
            set_name="setName",
            template_name="templateName",
        )
        """
        _response = self._raw_client.get_fast_template_by_set_and_template_name(
            set_name, template_name, request_options=request_options
        )
        return _response.data

    def get_fast_template_sets(
        self, *, show_disabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> TemplateSetList:
        """
        List all installed Template Sets.

        Parameters
        ----------
        show_disabled : typing.Optional[bool]
            Whether to show only disabled Template Sets.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateSetList
            A list of installed Template Sets

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.template_management.get_fast_template_sets()
        """
        _response = self._raw_client.get_fast_template_sets(
            show_disabled=show_disabled, request_options=request_options
        )
        return _response.data

    def post_fast_template_sets(
        self, *, request: PostFastTemplateSetsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> FastResponse200:
        """
        Installs a new template set from a variety of sources

        Parameters
        ----------
        request : PostFastTemplateSetsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            The Template Set installed successfully.

        Examples
        --------
        from fern.template_management import PostFastTemplateSetsRequestZero

        from fern import FernApi

        client = FernApi()
        client.template_management.post_fast_template_sets(
            request=PostFastTemplateSetsRequestZero(
                name="new_template_set",
            ),
        )
        """
        _response = self._raw_client.post_fast_template_sets(request=request, request_options=request_options)
        return _response.data

    def put_fast_template_sets(
        self, *, request: PutFastTemplateSetsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> FastResponse200:
        """
        Installs a new template set or updates existent templateset from a variety of sources

        Parameters
        ----------
        request : PutFastTemplateSetsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            The Template Set installed successfully.

        Examples
        --------
        from fern.template_management import PutFastTemplateSetsRequestZero

        from fern import FernApi

        client = FernApi()
        client.template_management.put_fast_template_sets(
            request=PutFastTemplateSetsRequestZero(
                name="new_template_set",
            ),
        )
        """
        _response = self._raw_client.put_fast_template_sets(request=request, request_options=request_options)
        return _response.data

    def delete_fast_template_sets(self, *, request_options: typing.Optional[RequestOptions] = None) -> FastResponse200:
        """
        Delete all installed Template Sets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            All Template Sets were deleted successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.template_management.delete_fast_template_sets()
        """
        _response = self._raw_client.delete_fast_template_sets(request_options=request_options)
        return _response.data

    def get_fast_template_sets_by_name(
        self, set_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TemplateSet:
        """
        Get information of Template Set with {setName}.

        Parameters
        ----------
        set_name : str
            The name of the Template Set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateSet
            A Template Set object.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.template_management.get_fast_template_sets_by_name(
            set_name="setName",
        )
        """
        _response = self._raw_client.get_fast_template_sets_by_name(set_name, request_options=request_options)
        return _response.data

    def delete_fast_template_set_by_name(
        self, set_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FastResponse200:
        """
        Deletes an installed Template Set specified by its name.

        Parameters
        ----------
        set_name : str
            The name of the Template Set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            The specified Template Set was deleted successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.template_management.delete_fast_template_set_by_name(
            set_name="setName",
        )
        """
        _response = self._raw_client.delete_fast_template_set_by_name(set_name, request_options=request_options)
        return _response.data


class AsyncTemplateManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTemplateManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTemplateManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTemplateManagementClient
        """
        return self._raw_client

    async def get_fast_templates(self, *, request_options: typing.Optional[RequestOptions] = None) -> TemplateNameList:
        """
        List all installed Templates.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateNameList
            An array of Template names.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.template_management.get_fast_templates()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fast_templates(request_options=request_options)
        return _response.data

    async def get_fast_template_by_set_and_template_name(
        self, set_name: str, template_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Template:
        """
        Get the Template by Template name and Template Set name.

        Parameters
        ----------
        set_name : str
            The name of Template Set the Template belongs to.

        template_name : str
            The name of the Template to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            A Template object.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.template_management.get_fast_template_by_set_and_template_name(
                set_name="setName",
                template_name="templateName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fast_template_by_set_and_template_name(
            set_name, template_name, request_options=request_options
        )
        return _response.data

    async def get_fast_template_sets(
        self, *, show_disabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> TemplateSetList:
        """
        List all installed Template Sets.

        Parameters
        ----------
        show_disabled : typing.Optional[bool]
            Whether to show only disabled Template Sets.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateSetList
            A list of installed Template Sets

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.template_management.get_fast_template_sets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fast_template_sets(
            show_disabled=show_disabled, request_options=request_options
        )
        return _response.data

    async def post_fast_template_sets(
        self, *, request: PostFastTemplateSetsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> FastResponse200:
        """
        Installs a new template set from a variety of sources

        Parameters
        ----------
        request : PostFastTemplateSetsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            The Template Set installed successfully.

        Examples
        --------
        import asyncio

        from fern.template_management import PostFastTemplateSetsRequestZero

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.template_management.post_fast_template_sets(
                request=PostFastTemplateSetsRequestZero(
                    name="new_template_set",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_fast_template_sets(request=request, request_options=request_options)
        return _response.data

    async def put_fast_template_sets(
        self, *, request: PutFastTemplateSetsRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> FastResponse200:
        """
        Installs a new template set or updates existent templateset from a variety of sources

        Parameters
        ----------
        request : PutFastTemplateSetsRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            The Template Set installed successfully.

        Examples
        --------
        import asyncio

        from fern.template_management import PutFastTemplateSetsRequestZero

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.template_management.put_fast_template_sets(
                request=PutFastTemplateSetsRequestZero(
                    name="new_template_set",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_fast_template_sets(request=request, request_options=request_options)
        return _response.data

    async def delete_fast_template_sets(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FastResponse200:
        """
        Delete all installed Template Sets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            All Template Sets were deleted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.template_management.delete_fast_template_sets()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_fast_template_sets(request_options=request_options)
        return _response.data

    async def get_fast_template_sets_by_name(
        self, set_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TemplateSet:
        """
        Get information of Template Set with {setName}.

        Parameters
        ----------
        set_name : str
            The name of the Template Set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateSet
            A Template Set object.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.template_management.get_fast_template_sets_by_name(
                set_name="setName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fast_template_sets_by_name(set_name, request_options=request_options)
        return _response.data

    async def delete_fast_template_set_by_name(
        self, set_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FastResponse200:
        """
        Deletes an installed Template Set specified by its name.

        Parameters
        ----------
        set_name : str
            The name of the Template Set.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FastResponse200
            The specified Template Set was deleted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.template_management.delete_fast_template_set_by_name(
                set_name="setName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_fast_template_set_by_name(set_name, request_options=request_options)
        return _response.data
