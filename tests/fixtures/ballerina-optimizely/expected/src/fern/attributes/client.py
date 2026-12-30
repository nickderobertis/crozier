

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attribute import Attribute
from ..types.attribute_condition_type import AttributeConditionType
from .raw_client import AsyncRawAttributesClient, RawAttributesClient


OMIT = typing.cast(typing.Any, ...)


class AttributesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAttributesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAttributesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAttributesClient
        """
        return self._raw_client

    def list_attributes(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Attribute]:
        """
        List Attributes under a Project

        Parameters
        ----------
        project_id : int
            The ID of the Project you would like to list all Attributes for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attribute]
            Return all Attributes in the specified Project

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.attributes.list_attributes(
            project_id=1,
        )
        """
        _response = self._raw_client.list_attributes(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_attribute(
        self,
        *,
        key: str,
        archived: typing.Optional[bool] = OMIT,
        condition_type: typing.Optional[AttributeConditionType] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        name: typing.Optional[str] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attribute:
        """
        Create an Attribue

        Parameters
        ----------
        key : str
            Unique string identifier for this Attribute within the project

        archived : typing.Optional[bool]
            Whether or not the Attribute has been archived

        condition_type : typing.Optional[AttributeConditionType]
            Whether this Attribute is a custom dimension or custom attribute. If this is a custom dimension, it belongs to an Optimizely Classic experiment and is read-only.

        description : typing.Optional[str]
            A short description of the Attribute

        id : typing.Optional[int]
            The unique identifier for the Attribute

        last_modified : typing.Optional[dt.datetime]
            The last time the Attribute was modified

        name : typing.Optional[str]
            The name of the Attribute. For Full Stack projects, the name will be set to the value of the key.

        project_id : typing.Optional[int]
            The ID of the project the Attribute belongs to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attribute
            Successfully created the Attribute

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.attributes.create_attribute(
            key="subscriber_status",
        )
        """
        _response = self._raw_client.create_attribute(
            key=key,
            archived=archived,
            condition_type=condition_type,
            description=description,
            id=id,
            last_modified=last_modified,
            name=name,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    def get_attribute(self, attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Attribute:
        """
        Get Attribute by ID

        Parameters
        ----------
        attribute_id : int
            The Attribute ID of the Attribute you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attribute
            Successfully retrieved Attribute

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.attributes.get_attribute(
            attribute_id=1,
        )
        """
        _response = self._raw_client.get_attribute(attribute_id, request_options=request_options)
        return _response.data

    def delete_attribute(self, attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete Attribute by ID

        Parameters
        ----------
        attribute_id : int
            The ID of the Attribute you'd like to delete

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
        client.attributes.delete_attribute(
            attribute_id=1,
        )
        """
        _response = self._raw_client.delete_attribute(attribute_id, request_options=request_options)
        return _response.data

    def update_attribute(
        self,
        attribute_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attribute:
        """
        Update an Attribute by ID

        Parameters
        ----------
        attribute_id : int
            The ID of the Attribute you'd like to update

        archived : typing.Optional[bool]
            Whether or not the Attribute has been archived

        description : typing.Optional[str]
            A short description of the Attribute

        key : typing.Optional[str]
            Unique string identifier for this Attribute within the project

        name : typing.Optional[str]
            The name of the Attribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attribute
            Successfully updated the Attribute

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.attributes.update_attribute(
            attribute_id=1,
        )
        """
        _response = self._raw_client.update_attribute(
            attribute_id,
            archived=archived,
            description=description,
            key=key,
            name=name,
            request_options=request_options,
        )
        return _response.data


class AsyncAttributesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAttributesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAttributesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAttributesClient
        """
        return self._raw_client

    async def list_attributes(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Attribute]:
        """
        List Attributes under a Project

        Parameters
        ----------
        project_id : int
            The ID of the Project you would like to list all Attributes for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attribute]
            Return all Attributes in the specified Project

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.attributes.list_attributes(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_attributes(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_attribute(
        self,
        *,
        key: str,
        archived: typing.Optional[bool] = OMIT,
        condition_type: typing.Optional[AttributeConditionType] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        name: typing.Optional[str] = OMIT,
        project_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attribute:
        """
        Create an Attribue

        Parameters
        ----------
        key : str
            Unique string identifier for this Attribute within the project

        archived : typing.Optional[bool]
            Whether or not the Attribute has been archived

        condition_type : typing.Optional[AttributeConditionType]
            Whether this Attribute is a custom dimension or custom attribute. If this is a custom dimension, it belongs to an Optimizely Classic experiment and is read-only.

        description : typing.Optional[str]
            A short description of the Attribute

        id : typing.Optional[int]
            The unique identifier for the Attribute

        last_modified : typing.Optional[dt.datetime]
            The last time the Attribute was modified

        name : typing.Optional[str]
            The name of the Attribute. For Full Stack projects, the name will be set to the value of the key.

        project_id : typing.Optional[int]
            The ID of the project the Attribute belongs to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attribute
            Successfully created the Attribute

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.attributes.create_attribute(
                key="subscriber_status",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_attribute(
            key=key,
            archived=archived,
            condition_type=condition_type,
            description=description,
            id=id,
            last_modified=last_modified,
            name=name,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    async def get_attribute(
        self, attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Attribute:
        """
        Get Attribute by ID

        Parameters
        ----------
        attribute_id : int
            The Attribute ID of the Attribute you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attribute
            Successfully retrieved Attribute

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.attributes.get_attribute(
                attribute_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_attribute(attribute_id, request_options=request_options)
        return _response.data

    async def delete_attribute(
        self, attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete Attribute by ID

        Parameters
        ----------
        attribute_id : int
            The ID of the Attribute you'd like to delete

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
            await client.attributes.delete_attribute(
                attribute_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_attribute(attribute_id, request_options=request_options)
        return _response.data

    async def update_attribute(
        self,
        attribute_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attribute:
        """
        Update an Attribute by ID

        Parameters
        ----------
        attribute_id : int
            The ID of the Attribute you'd like to update

        archived : typing.Optional[bool]
            Whether or not the Attribute has been archived

        description : typing.Optional[str]
            A short description of the Attribute

        key : typing.Optional[str]
            Unique string identifier for this Attribute within the project

        name : typing.Optional[str]
            The name of the Attribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attribute
            Successfully updated the Attribute

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.attributes.update_attribute(
                attribute_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_attribute(
            attribute_id,
            archived=archived,
            description=description,
            key=key,
            name=name,
            request_options=request_options,
        )
        return _response.data
