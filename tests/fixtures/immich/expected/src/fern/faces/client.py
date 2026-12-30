

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_face_response_dto import AssetFaceResponseDto
from ..types.person_response_dto import PersonResponseDto
from .raw_client import AsyncRawFacesClient, RawFacesClient


OMIT = typing.cast(typing.Any, ...)


class FacesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFacesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFacesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFacesClient
        """
        return self._raw_client

    def get_faces(
        self, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetFaceResponseDto]:
        """
        Retrieve all faces belonging to an asset.

        Parameters
        ----------
        id : str
            Face ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetFaceResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.faces.get_faces(
            id="id",
        )
        """
        _response = self._raw_client.get_faces(id=id, request_options=request_options)
        return _response.data

    def create_face(
        self,
        *,
        asset_id: str,
        height: int,
        image_height: int,
        image_width: int,
        person_id: str,
        width: int,
        x: int,
        y: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new face that has not been discovered by facial recognition. The content of the bounding box is considered a face.

        Parameters
        ----------
        asset_id : str
            Asset ID

        height : int
            Face bounding box height

        image_height : int
            Image height in pixels

        image_width : int
            Image width in pixels

        person_id : str
            Person ID

        width : int
            Face bounding box width

        x : int
            Face bounding box X coordinate

        y : int
            Face bounding box Y coordinate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.faces.create_face(
            asset_id="assetId",
            height=1,
            image_height=1,
            image_width=1,
            person_id="personId",
            width=1,
            x=1,
            y=1,
        )
        """
        _response = self._raw_client.create_face(
            asset_id=asset_id,
            height=height,
            image_height=image_height,
            image_width=image_width,
            person_id=person_id,
            width=width,
            x=x,
            y=y,
            request_options=request_options,
        )
        return _response.data

    def reassign_faces_by_id(
        self, id_path_param: str, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PersonResponseDto:
        """
        Re-assign the face provided in the body to the person identified by the id in the path parameter.

        Parameters
        ----------
        id_path_param : str

        id : str
            Face ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersonResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.faces.reassign_faces_by_id(
            id_path_param="id",
            id="id",
        )
        """
        _response = self._raw_client.reassign_faces_by_id(id_path_param, id=id, request_options=request_options)
        return _response.data

    def delete_face(self, id: str, *, force: bool, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a face identified by the id. Optionally can be force deleted.

        Parameters
        ----------
        id : str

        force : bool
            Force delete even if person has other faces

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.faces.delete_face(
            id="id",
            force=True,
        )
        """
        _response = self._raw_client.delete_face(id, force=force, request_options=request_options)
        return _response.data


class AsyncFacesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFacesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFacesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFacesClient
        """
        return self._raw_client

    async def get_faces(
        self, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetFaceResponseDto]:
        """
        Retrieve all faces belonging to an asset.

        Parameters
        ----------
        id : str
            Face ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetFaceResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.faces.get_faces(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_faces(id=id, request_options=request_options)
        return _response.data

    async def create_face(
        self,
        *,
        asset_id: str,
        height: int,
        image_height: int,
        image_width: int,
        person_id: str,
        width: int,
        x: int,
        y: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new face that has not been discovered by facial recognition. The content of the bounding box is considered a face.

        Parameters
        ----------
        asset_id : str
            Asset ID

        height : int
            Face bounding box height

        image_height : int
            Image height in pixels

        image_width : int
            Image width in pixels

        person_id : str
            Person ID

        width : int
            Face bounding box width

        x : int
            Face bounding box X coordinate

        y : int
            Face bounding box Y coordinate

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.faces.create_face(
                asset_id="assetId",
                height=1,
                image_height=1,
                image_width=1,
                person_id="personId",
                width=1,
                x=1,
                y=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_face(
            asset_id=asset_id,
            height=height,
            image_height=image_height,
            image_width=image_width,
            person_id=person_id,
            width=width,
            x=x,
            y=y,
            request_options=request_options,
        )
        return _response.data

    async def reassign_faces_by_id(
        self, id_path_param: str, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PersonResponseDto:
        """
        Re-assign the face provided in the body to the person identified by the id in the path parameter.

        Parameters
        ----------
        id_path_param : str

        id : str
            Face ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PersonResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.faces.reassign_faces_by_id(
                id_path_param="id",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reassign_faces_by_id(id_path_param, id=id, request_options=request_options)
        return _response.data

    async def delete_face(
        self, id: str, *, force: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a face identified by the id. Optionally can be force deleted.

        Parameters
        ----------
        id : str

        force : bool
            Force delete even if person has other faces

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.faces.delete_face(
                id="id",
                force=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_face(id, force=force, request_options=request_options)
        return _response.data
