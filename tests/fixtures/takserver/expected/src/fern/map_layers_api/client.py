

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_collection_map_layer import ApiResponseCollectionMapLayer
from ..types.api_response_map_layer import ApiResponseMapLayer
from .raw_client import AsyncRawMapLayersApiClient, RawMapLayersApiClient


OMIT = typing.cast(typing.Any, ...)


class MapLayersApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMapLayersApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMapLayersApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMapLayersApiClient
        """
        return self._raw_client

    def create_map_layer1(
        self,
        *,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseMapLayer:
        """
        Parameters
        ----------
        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.map_layers_api.create_map_layer1()
        """
        _response = self._raw_client.create_map_layer1(
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            creator_uid=creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

    def update_map_layer1(
        self,
        *,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseMapLayer:
        """
        Parameters
        ----------
        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.map_layers_api.update_map_layer1()
        """
        _response = self._raw_client.update_map_layer1(
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            creator_uid=creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

    def get_map_layer_for_uid(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapLayer:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.map_layers_api.get_map_layer_for_uid(
            uid="uid",
        )
        """
        _response = self._raw_client.get_map_layer_for_uid(uid, request_options=request_options)
        return _response.data

    def delete_map_layer1(self, uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.map_layers_api.delete_map_layer1(
            uid="uid",
        )
        """
        _response = self._raw_client.delete_map_layer1(uid, request_options=request_options)
        return _response.data

    def get_all_map_layers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseCollectionMapLayer:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionMapLayer
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.map_layers_api.get_all_map_layers()
        """
        _response = self._raw_client.get_all_map_layers(request_options=request_options)
        return _response.data


class AsyncMapLayersApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMapLayersApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMapLayersApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMapLayersApiClient
        """
        return self._raw_client

    async def create_map_layer1(
        self,
        *,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseMapLayer:
        """
        Parameters
        ----------
        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.map_layers_api.create_map_layer1()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_map_layer1(
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            creator_uid=creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

    async def update_map_layer1(
        self,
        *,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseMapLayer:
        """
        Parameters
        ----------
        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.map_layers_api.update_map_layer1()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_map_layer1(
            min_zoom=min_zoom,
            max_zoom=max_zoom,
            north=north,
            south=south,
            east=east,
            west=west,
            uid=uid,
            creator_uid=creator_uid,
            name=name,
            description=description,
            type=type,
            url=url,
            tile_type=tile_type,
            server_parts=server_parts,
            background_color=background_color,
            tile_update=tile_update,
            additional_parameters=additional_parameters,
            coordinate_system=coordinate_system,
            version=version,
            layers=layers,
            path=path,
            after=after,
            opacity=opacity,
            create_time=create_time,
            modified_time=modified_time,
            default_layer=default_layer,
            enabled=enabled,
            ignore_errors=ignore_errors,
            invert_y_coordinate=invert_y_coordinate,
            request_options=request_options,
        )
        return _response.data

    async def get_map_layer_for_uid(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMapLayer:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMapLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.map_layers_api.get_map_layer_for_uid(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_map_layer_for_uid(uid, request_options=request_options)
        return _response.data

    async def delete_map_layer1(self, uid: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.map_layers_api.delete_map_layer1(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_map_layer1(uid, request_options=request_options)
        return _response.data

    async def get_all_map_layers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseCollectionMapLayer:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionMapLayer
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.map_layers_api.get_all_map_layers()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_map_layers(request_options=request_options)
        return _response.data
