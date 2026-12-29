

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.application_id import ApplicationId
from ..types.application_list import ApplicationList
from ..types.application_lists import ApplicationLists
from ..types.application_usage_response import ApplicationUsageResponse
from ..types.attribute_name_in_query import AttributeNameInQuery
from .raw_client import AsyncRawApplicationListsClient, RawApplicationListsClient


OMIT = typing.cast(typing.Any, ...)


class ApplicationListsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApplicationListsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApplicationListsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApplicationListsClient
        """
        return self._raw_client

    def get_application_lists(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApplicationLists:
        """
        Get the application lists and the number of application lists for the organization.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationLists
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_lists.get_application_lists()
        """
        _response = self._raw_client.get_application_lists(request_options=request_options)
        return _response.data

    def create_application_list(
        self,
        *,
        application_list_name: str,
        is_default: bool,
        application_ids: typing.Sequence[ApplicationId],
        application_category_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationList:
        """
        Create an application list for the organization.

        Parameters
        ----------
        application_list_name : str
            The descriptive label for the application list.

        is_default : bool
            Specifies whether the application list is the default application list.

        application_ids : typing.Sequence[ApplicationId]
            The list of IDs for the applications.

        application_category_ids : typing.Optional[typing.Sequence[int]]
            The list of IDs for the application categories.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationList
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_lists.create_application_list(
            application_list_name="New Application List-5-24-24",
            is_default=False,
            application_ids=[40, 43],
            application_category_ids=[353546],
        )
        """
        _response = self._raw_client.create_application_list(
            application_list_name=application_list_name,
            is_default=is_default,
            application_ids=application_ids,
            application_category_ids=application_category_ids,
            request_options=request_options,
        )
        return _response.data

    def get_application_list(
        self, application_list_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationList:
        """
        Get the properties of an application list.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationList
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_lists.get_application_list(
            application_list_id=1,
        )
        """
        _response = self._raw_client.get_application_list(application_list_id, request_options=request_options)
        return _response.data

    def put_application_list(
        self,
        application_list_id: int,
        *,
        application_list_name: str,
        is_default: bool,
        application_ids: typing.Sequence[ApplicationId],
        application_category_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationList:
        """
        Update the properties on the application list.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        application_list_name : str
            The descriptive label for the application list.

        is_default : bool
            Specifies whether the application list is the default application list.

        application_ids : typing.Sequence[ApplicationId]
            The list of IDs for the applications.

        application_category_ids : typing.Optional[typing.Sequence[int]]
            The list of IDs for the application categories.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationList
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_lists.put_application_list(
            application_list_id=1,
            application_list_name="New Application List- empty",
            is_default=False,
            application_ids=[40, 43],
            application_category_ids=[353546],
        )
        """
        _response = self._raw_client.put_application_list(
            application_list_id,
            application_list_name=application_list_name,
            is_default=is_default,
            application_ids=application_ids,
            application_category_ids=application_category_ids,
            request_options=request_options,
        )
        return _response.data

    def delete_application_list(
        self, application_list_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationLists:
        """
        Delete the application list from the organization.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationLists
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_lists.delete_application_list(
            application_list_id=1,
        )
        """
        _response = self._raw_client.delete_application_list(application_list_id, request_options=request_options)
        return _response.data

    def update_usage_applications(
        self,
        *,
        attribute_name: AttributeNameInQuery,
        attribute_value: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationUsageResponse:
        """
        Get the list of application information for the application lists.

        Parameters
        ----------
        attribute_name : AttributeNameInQuery
            Filter on the name of the rule attribute.

        attribute_value : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Filter on the value of the rule attribute.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationUsageResponse
            OK

        Examples
        --------
        from fern import AttributeNameInQuery, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.application_lists.update_usage_applications(
            attribute_name=AttributeNameInQuery.UMBRELLA_DESTINATION_APPLICATION_IDS,
            attribute_value=[1],
        )
        """
        _response = self._raw_client.update_usage_applications(
            attribute_name=attribute_name, attribute_value=attribute_value, request_options=request_options
        )
        return _response.data


class AsyncApplicationListsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApplicationListsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApplicationListsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApplicationListsClient
        """
        return self._raw_client

    async def get_application_lists(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationLists:
        """
        Get the application lists and the number of application lists for the organization.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationLists
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_lists.get_application_lists()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_application_lists(request_options=request_options)
        return _response.data

    async def create_application_list(
        self,
        *,
        application_list_name: str,
        is_default: bool,
        application_ids: typing.Sequence[ApplicationId],
        application_category_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationList:
        """
        Create an application list for the organization.

        Parameters
        ----------
        application_list_name : str
            The descriptive label for the application list.

        is_default : bool
            Specifies whether the application list is the default application list.

        application_ids : typing.Sequence[ApplicationId]
            The list of IDs for the applications.

        application_category_ids : typing.Optional[typing.Sequence[int]]
            The list of IDs for the application categories.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationList
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_lists.create_application_list(
                application_list_name="New Application List-5-24-24",
                is_default=False,
                application_ids=[40, 43],
                application_category_ids=[353546],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_application_list(
            application_list_name=application_list_name,
            is_default=is_default,
            application_ids=application_ids,
            application_category_ids=application_category_ids,
            request_options=request_options,
        )
        return _response.data

    async def get_application_list(
        self, application_list_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationList:
        """
        Get the properties of an application list.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationList
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_lists.get_application_list(
                application_list_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_application_list(application_list_id, request_options=request_options)
        return _response.data

    async def put_application_list(
        self,
        application_list_id: int,
        *,
        application_list_name: str,
        is_default: bool,
        application_ids: typing.Sequence[ApplicationId],
        application_category_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationList:
        """
        Update the properties on the application list.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        application_list_name : str
            The descriptive label for the application list.

        is_default : bool
            Specifies whether the application list is the default application list.

        application_ids : typing.Sequence[ApplicationId]
            The list of IDs for the applications.

        application_category_ids : typing.Optional[typing.Sequence[int]]
            The list of IDs for the application categories.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationList
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_lists.put_application_list(
                application_list_id=1,
                application_list_name="New Application List- empty",
                is_default=False,
                application_ids=[40, 43],
                application_category_ids=[353546],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_application_list(
            application_list_id,
            application_list_name=application_list_name,
            is_default=is_default,
            application_ids=application_ids,
            application_category_ids=application_category_ids,
            request_options=request_options,
        )
        return _response.data

    async def delete_application_list(
        self, application_list_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApplicationLists:
        """
        Delete the application list from the organization.

        Parameters
        ----------
        application_list_id : int
            The ID of the application list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationLists
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_lists.delete_application_list(
                application_list_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_application_list(application_list_id, request_options=request_options)
        return _response.data

    async def update_usage_applications(
        self,
        *,
        attribute_name: AttributeNameInQuery,
        attribute_value: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationUsageResponse:
        """
        Get the list of application information for the application lists.

        Parameters
        ----------
        attribute_name : AttributeNameInQuery
            Filter on the name of the rule attribute.

        attribute_value : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Filter on the value of the rule attribute.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationUsageResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeNameInQuery

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.application_lists.update_usage_applications(
                attribute_name=AttributeNameInQuery.UMBRELLA_DESTINATION_APPLICATION_IDS,
                attribute_value=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_usage_applications(
            attribute_name=attribute_name, attribute_value=attribute_value, request_options=request_options
        )
        return _response.data
