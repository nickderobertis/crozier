

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.list_attribute import ListAttribute
from ..types.list_attribute_list_type import ListAttributeListType
from .raw_client import AsyncRawListAttributesClient, RawListAttributesClient
from .types.list_attribute_update_list_type import ListAttributeUpdateListType


OMIT = typing.cast(typing.Any, ...)


class ListAttributesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawListAttributesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawListAttributesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawListAttributesClient
        """
        return self._raw_client

    def list_list_attributes(
        self, *, project_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ListAttribute]:
        """
        Get all of the List Attributes that have been created in a given project.

        Parameters
        ----------
        project_id : int
            The ID of the project for which you would like to get List Attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ListAttribute]
            Return all List Attributes in the specified Project

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_attributes.list_list_attributes(
            project_id=1,
        )
        """
        _response = self._raw_client.list_list_attributes(project_id=project_id, request_options=request_options)
        return _response.data

    def create_list_attribute(
        self,
        *,
        key_field: str,
        name: str,
        project_id: int,
        account_id: typing.Optional[int] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        aws_access_key: typing.Optional[str] = OMIT,
        aws_secret_key: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        list_content: typing.Optional[str] = OMIT,
        list_type: typing.Optional[ListAttributeListType] = OMIT,
        s3path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAttribute:
        """
        Create a List Attribue with provided `name`, `list_type` and `key_field`. Fields `description` and `list_content` are optional.

        Parameters
        ----------
        key_field : str
            The name of the object which holds targeting ids on your website

        name : str
            A unique, human-readable name for the List Attribute

        project_id : int
            The ID of the project the List Attribute belongs to

        account_id : typing.Optional[int]
            The unique identifier for the Optimizely account

        archived : typing.Optional[bool]
            Whether or not the List Attribute has been archived

        aws_access_key : typing.Optional[str]
            AWS access key to upload List Attribute source file to S3

        aws_secret_key : typing.Optional[str]
            AWS secret key to upload List Attribute source file to S3

        created : typing.Optional[dt.datetime]
            Time when the List Attribute was created

        description : typing.Optional[str]
            A short description of the List Attribute

        id : typing.Optional[int]
            The unique identifier for the List Attribute

        last_modified : typing.Optional[dt.datetime]
            The last time the List Attribute was modified

        list_content : typing.Optional[str]
            A comma separated string of IDs or ZIP Codes. Items will be matched against the key_field to determine if an active visitor should be targeted by the list.  Note that if the list currently contains data, providing this value will overwrite the previous data.

        list_type : typing.Optional[ListAttributeListType]
            The type of data object which holds targeting ids on your website (cookies, query parameters, zip codes, Global JS variables)

        s3path : typing.Optional[str]
            S3 path containing files used to populate the List Attribute with data. Can be used with an S3 client or CLI to upload data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAttribute
            Successfully created the List Attribute

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_attributes.create_list_attribute(
            key_field="key_field",
            name="SubscriberStatus",
            project_id=1,
        )
        """
        _response = self._raw_client.create_list_attribute(
            key_field=key_field,
            name=name,
            project_id=project_id,
            account_id=account_id,
            archived=archived,
            aws_access_key=aws_access_key,
            aws_secret_key=aws_secret_key,
            created=created,
            description=description,
            id=id,
            last_modified=last_modified,
            list_content=list_content,
            list_type=list_type,
            s3path=s3path,
            request_options=request_options,
        )
        return _response.data

    def get_list_attribute(
        self, list_attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListAttribute:
        """
        Get metadata for a single List Attribute.

        Parameters
        ----------
        list_attribute_id : int
            the unique identifier for the List Attribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAttribute
            Successfully retrieved List Attribute

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_attributes.get_list_attribute(
            list_attribute_id=1,
        )
        """
        _response = self._raw_client.get_list_attribute(list_attribute_id, request_options=request_options)
        return _response.data

    def archive_list_attribute(
        self, list_attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Archive List Attribute by ID

        Parameters
        ----------
        list_attribute_id : int
            The ID of the List Attribute you'd like to archive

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
        client.list_attributes.archive_list_attribute(
            list_attribute_id=1,
        )
        """
        _response = self._raw_client.archive_list_attribute(list_attribute_id, request_options=request_options)
        return _response.data

    def update_list_attribute(
        self,
        list_attribute_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        key_field: typing.Optional[str] = OMIT,
        list_content: typing.Optional[str] = OMIT,
        list_type: typing.Optional[ListAttributeUpdateListType] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAttribute:
        """
        Overwrite the List Attribute with the provided id. Required arguments are identical to creating a new List Attribute.

        Parameters
        ----------
        list_attribute_id : int
            The ID of the List Attribute you'd like to update

        archived : typing.Optional[bool]
            Whether or not the List Attribute has been archived

        description : typing.Optional[str]
            A short description of the List Attribute

        key_field : typing.Optional[str]
            The name of the object which holds targeting ids on your website

        list_content : typing.Optional[str]
            A comma separated string of IDs or ZIP Codes. Items will be matched against the key_field to determine if an active visitor should be targeted by the list.  Note that if the list currently contains data, providing this value will overwrite the previous data.

        list_type : typing.Optional[ListAttributeUpdateListType]
            The type of data object which holds targeting ids on your website (cookies, query parameters, zip codes, Global JS variables)

        name : typing.Optional[str]
            A unique, human-readable name for the List Attribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAttribute
            Successfully updated the List Attribute

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_attributes.update_list_attribute(
            list_attribute_id=1,
        )
        """
        _response = self._raw_client.update_list_attribute(
            list_attribute_id,
            archived=archived,
            description=description,
            key_field=key_field,
            list_content=list_content,
            list_type=list_type,
            name=name,
            request_options=request_options,
        )
        return _response.data


class AsyncListAttributesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawListAttributesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawListAttributesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawListAttributesClient
        """
        return self._raw_client

    async def list_list_attributes(
        self, *, project_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ListAttribute]:
        """
        Get all of the List Attributes that have been created in a given project.

        Parameters
        ----------
        project_id : int
            The ID of the project for which you would like to get List Attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ListAttribute]
            Return all List Attributes in the specified Project

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_attributes.list_list_attributes(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_list_attributes(project_id=project_id, request_options=request_options)
        return _response.data

    async def create_list_attribute(
        self,
        *,
        key_field: str,
        name: str,
        project_id: int,
        account_id: typing.Optional[int] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        aws_access_key: typing.Optional[str] = OMIT,
        aws_secret_key: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        list_content: typing.Optional[str] = OMIT,
        list_type: typing.Optional[ListAttributeListType] = OMIT,
        s3path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAttribute:
        """
        Create a List Attribue with provided `name`, `list_type` and `key_field`. Fields `description` and `list_content` are optional.

        Parameters
        ----------
        key_field : str
            The name of the object which holds targeting ids on your website

        name : str
            A unique, human-readable name for the List Attribute

        project_id : int
            The ID of the project the List Attribute belongs to

        account_id : typing.Optional[int]
            The unique identifier for the Optimizely account

        archived : typing.Optional[bool]
            Whether or not the List Attribute has been archived

        aws_access_key : typing.Optional[str]
            AWS access key to upload List Attribute source file to S3

        aws_secret_key : typing.Optional[str]
            AWS secret key to upload List Attribute source file to S3

        created : typing.Optional[dt.datetime]
            Time when the List Attribute was created

        description : typing.Optional[str]
            A short description of the List Attribute

        id : typing.Optional[int]
            The unique identifier for the List Attribute

        last_modified : typing.Optional[dt.datetime]
            The last time the List Attribute was modified

        list_content : typing.Optional[str]
            A comma separated string of IDs or ZIP Codes. Items will be matched against the key_field to determine if an active visitor should be targeted by the list.  Note that if the list currently contains data, providing this value will overwrite the previous data.

        list_type : typing.Optional[ListAttributeListType]
            The type of data object which holds targeting ids on your website (cookies, query parameters, zip codes, Global JS variables)

        s3path : typing.Optional[str]
            S3 path containing files used to populate the List Attribute with data. Can be used with an S3 client or CLI to upload data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAttribute
            Successfully created the List Attribute

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_attributes.create_list_attribute(
                key_field="key_field",
                name="SubscriberStatus",
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_list_attribute(
            key_field=key_field,
            name=name,
            project_id=project_id,
            account_id=account_id,
            archived=archived,
            aws_access_key=aws_access_key,
            aws_secret_key=aws_secret_key,
            created=created,
            description=description,
            id=id,
            last_modified=last_modified,
            list_content=list_content,
            list_type=list_type,
            s3path=s3path,
            request_options=request_options,
        )
        return _response.data

    async def get_list_attribute(
        self, list_attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListAttribute:
        """
        Get metadata for a single List Attribute.

        Parameters
        ----------
        list_attribute_id : int
            the unique identifier for the List Attribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAttribute
            Successfully retrieved List Attribute

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_attributes.get_list_attribute(
                list_attribute_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_list_attribute(list_attribute_id, request_options=request_options)
        return _response.data

    async def archive_list_attribute(
        self, list_attribute_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Archive List Attribute by ID

        Parameters
        ----------
        list_attribute_id : int
            The ID of the List Attribute you'd like to archive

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
            await client.list_attributes.archive_list_attribute(
                list_attribute_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.archive_list_attribute(list_attribute_id, request_options=request_options)
        return _response.data

    async def update_list_attribute(
        self,
        list_attribute_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        key_field: typing.Optional[str] = OMIT,
        list_content: typing.Optional[str] = OMIT,
        list_type: typing.Optional[ListAttributeUpdateListType] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListAttribute:
        """
        Overwrite the List Attribute with the provided id. Required arguments are identical to creating a new List Attribute.

        Parameters
        ----------
        list_attribute_id : int
            The ID of the List Attribute you'd like to update

        archived : typing.Optional[bool]
            Whether or not the List Attribute has been archived

        description : typing.Optional[str]
            A short description of the List Attribute

        key_field : typing.Optional[str]
            The name of the object which holds targeting ids on your website

        list_content : typing.Optional[str]
            A comma separated string of IDs or ZIP Codes. Items will be matched against the key_field to determine if an active visitor should be targeted by the list.  Note that if the list currently contains data, providing this value will overwrite the previous data.

        list_type : typing.Optional[ListAttributeUpdateListType]
            The type of data object which holds targeting ids on your website (cookies, query parameters, zip codes, Global JS variables)

        name : typing.Optional[str]
            A unique, human-readable name for the List Attribute

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListAttribute
            Successfully updated the List Attribute

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_attributes.update_list_attribute(
                list_attribute_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_list_attribute(
            list_attribute_id,
            archived=archived,
            description=description,
            key_field=key_field,
            list_content=list_content,
            list_type=list_type,
            name=name,
            request_options=request_options,
        )
        return _response.data
