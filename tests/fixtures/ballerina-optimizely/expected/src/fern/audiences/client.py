

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.audience import Audience
from .raw_client import AsyncRawAudiencesClient, RawAudiencesClient


OMIT = typing.cast(typing.Any, ...)


class AudiencesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAudiencesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAudiencesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAudiencesClient
        """
        return self._raw_client

    def list_audiences(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Audience]:
        """
        List Audiences for a Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you would like to list all Audiences for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Audience]
            Return all Audiences

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.audiences.list_audiences(
            project_id=1,
        )
        """
        _response = self._raw_client.list_audiences(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_audience(
        self,
        *,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        name: typing.Optional[str] = OMIT,
        segmentation: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Audience:
        """
        Create an Audience for a Project

        Parameters
        ----------
        project_id : int
            The ID of the Project the Audience was created in

        archived : typing.Optional[bool]
            Whether the Audience has been archived

        conditions : typing.Optional[str]
            A string defining the targeting rules for an Audience

        created : typing.Optional[dt.datetime]
            The time the Audience was initially created

        description : typing.Optional[str]
            A short description of the Audience

        id : typing.Optional[int]
            The unique identifier for the Audience

        is_classic : typing.Optional[bool]
            Whether or not Audience is a classic Audience. If true, the Audience is only compatible with classic Experiments. Otherwise, the Audience may be used in Optimizely X Campaigns.

        last_modified : typing.Optional[dt.datetime]
            The last time the Audience was modified

        name : typing.Optional[str]
            The name of the Audience

        segmentation : typing.Optional[bool]
            True if the Audience is available for segmentation on the results page (Audiences can only be used for segmentation in Optimizely Classic). Set to False if you intend to use this Audience only in Optimizely X. Note that a maximum of 10 Audiences can have segmentation set to True in any given Optimizely Classic project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Audience
            Return the created Audience

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.audiences.create_audience(
            project_id=1000,
        )
        """
        _response = self._raw_client.create_audience(
            project_id=project_id,
            archived=archived,
            conditions=conditions,
            created=created,
            description=description,
            id=id,
            is_classic=is_classic,
            last_modified=last_modified,
            name=name,
            segmentation=segmentation,
            request_options=request_options,
        )
        return _response.data

    def get_audience(self, audience_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Audience:
        """
        Get metadata for a single Audience

        Parameters
        ----------
        audience_id : int
            The Audience ID of the Audience you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Audience
            Return Audience info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.audiences.get_audience(
            audience_id=1,
        )
        """
        _response = self._raw_client.get_audience(audience_id, request_options=request_options)
        return _response.data

    def update_audience(
        self,
        audience_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        segmentation: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Audience:
        """
        Update an Audience for a Project

        Parameters
        ----------
        audience_id : int
            The Audience ID of the Audience you want to change

        archived : typing.Optional[bool]
            True if the Audience has been archived

        conditions : typing.Optional[str]
            A string defining the targeting rules for an Audience

        description : typing.Optional[str]
            A short description of the Audience

        name : typing.Optional[str]
            The name of the Audience

        segmentation : typing.Optional[bool]
            True if the Audience is available for segmentation on the results page (Enterprise plans only)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Audience
            Return the created Audience

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.audiences.update_audience(
            audience_id=1,
        )
        """
        _response = self._raw_client.update_audience(
            audience_id,
            archived=archived,
            conditions=conditions,
            description=description,
            name=name,
            segmentation=segmentation,
            request_options=request_options,
        )
        return _response.data


class AsyncAudiencesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAudiencesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAudiencesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAudiencesClient
        """
        return self._raw_client

    async def list_audiences(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Audience]:
        """
        List Audiences for a Project

        Parameters
        ----------
        project_id : int
            The Project ID of the Project you would like to list all Audiences for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Audience]
            Return all Audiences

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.audiences.list_audiences(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_audiences(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_audience(
        self,
        *,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_classic: typing.Optional[bool] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        name: typing.Optional[str] = OMIT,
        segmentation: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Audience:
        """
        Create an Audience for a Project

        Parameters
        ----------
        project_id : int
            The ID of the Project the Audience was created in

        archived : typing.Optional[bool]
            Whether the Audience has been archived

        conditions : typing.Optional[str]
            A string defining the targeting rules for an Audience

        created : typing.Optional[dt.datetime]
            The time the Audience was initially created

        description : typing.Optional[str]
            A short description of the Audience

        id : typing.Optional[int]
            The unique identifier for the Audience

        is_classic : typing.Optional[bool]
            Whether or not Audience is a classic Audience. If true, the Audience is only compatible with classic Experiments. Otherwise, the Audience may be used in Optimizely X Campaigns.

        last_modified : typing.Optional[dt.datetime]
            The last time the Audience was modified

        name : typing.Optional[str]
            The name of the Audience

        segmentation : typing.Optional[bool]
            True if the Audience is available for segmentation on the results page (Audiences can only be used for segmentation in Optimizely Classic). Set to False if you intend to use this Audience only in Optimizely X. Note that a maximum of 10 Audiences can have segmentation set to True in any given Optimizely Classic project.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Audience
            Return the created Audience

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.audiences.create_audience(
                project_id=1000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_audience(
            project_id=project_id,
            archived=archived,
            conditions=conditions,
            created=created,
            description=description,
            id=id,
            is_classic=is_classic,
            last_modified=last_modified,
            name=name,
            segmentation=segmentation,
            request_options=request_options,
        )
        return _response.data

    async def get_audience(
        self, audience_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Audience:
        """
        Get metadata for a single Audience

        Parameters
        ----------
        audience_id : int
            The Audience ID of the Audience you want to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Audience
            Return Audience info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.audiences.get_audience(
                audience_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_audience(audience_id, request_options=request_options)
        return _response.data

    async def update_audience(
        self,
        audience_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        conditions: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        segmentation: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Audience:
        """
        Update an Audience for a Project

        Parameters
        ----------
        audience_id : int
            The Audience ID of the Audience you want to change

        archived : typing.Optional[bool]
            True if the Audience has been archived

        conditions : typing.Optional[str]
            A string defining the targeting rules for an Audience

        description : typing.Optional[str]
            A short description of the Audience

        name : typing.Optional[str]
            The name of the Audience

        segmentation : typing.Optional[bool]
            True if the Audience is available for segmentation on the results page (Enterprise plans only)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Audience
            Return the created Audience

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.audiences.update_audience(
                audience_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_audience(
            audience_id,
            archived=archived,
            conditions=conditions,
            description=description,
            name=name,
            segmentation=segmentation,
            request_options=request_options,
        )
        return _response.data
