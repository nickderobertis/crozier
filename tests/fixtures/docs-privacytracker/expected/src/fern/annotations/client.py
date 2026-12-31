

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.annotation import Annotation
from .raw_client import AsyncRawAnnotationsClient, RawAnnotationsClient
from .types.get_api_annotations_request_visibility import GetApiAnnotationsRequestVisibility
from .types.get_api_annotations_response import GetApiAnnotationsResponse
from .types.patch_api_annotations_id_request_tag import PatchApiAnnotationsIdRequestTag
from .types.patch_api_annotations_id_request_visibility import PatchApiAnnotationsIdRequestVisibility
from .types.post_api_annotations_request_tag import PostApiAnnotationsRequestTag
from .types.post_api_annotations_request_visibility import PostApiAnnotationsRequestVisibility


OMIT = typing.cast(typing.Any, ...)


class AnnotationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAnnotationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAnnotationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAnnotationsClient
        """
        return self._raw_client

    def list_annotations(
        self,
        *,
        app_id: typing.Optional[int] = None,
        visibility: typing.Optional[GetApiAnnotationsRequestVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiAnnotationsResponse:
        """
        Parameters
        ----------
        app_id : typing.Optional[int]
            Filter to one app.

        visibility : typing.Optional[GetApiAnnotationsRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiAnnotationsResponse
            Annotation list.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.annotations.list_annotations()
        """
        _response = self._raw_client.list_annotations(
            app_id=app_id, visibility=visibility, request_options=request_options
        )
        return _response.data

    def create_an_annotation(
        self,
        *,
        app_id: int,
        body: str,
        tag: PostApiAnnotationsRequestTag,
        visibility: PostApiAnnotationsRequestVisibility,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Annotation:
        """
        Parameters
        ----------
        app_id : int

        body : str

        tag : PostApiAnnotationsRequestTag

        visibility : PostApiAnnotationsRequestVisibility

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Annotation
            Created.

        Examples
        --------
        from fern.annotations import (
            PostApiAnnotationsRequestTag,
            PostApiAnnotationsRequestVisibility,
        )

        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.annotations.create_an_annotation(
            app_id=1000000,
            body="body",
            tag=PostApiAnnotationsRequestTag.CONCERN,
            visibility=PostApiAnnotationsRequestVisibility.EXPORT,
        )
        """
        _response = self._raw_client.create_an_annotation(
            app_id=app_id, body=body, tag=tag, visibility=visibility, request_options=request_options
        )
        return _response.data

    def restore_a_soft_deleted_annotation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Used by the 30-second undo affordance.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.annotations.restore_a_soft_deleted_annotation(
            id=1000000,
        )
        """
        _response = self._raw_client.restore_a_soft_deleted_annotation(id, request_options=request_options)
        return _response.data

    def soft_delete_an_annotation(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Marks the annotation deleted. A 30-second undo window is enforced client-side; after that it stays soft-deleted.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.annotations.soft_delete_an_annotation(
            id=1000000,
        )
        """
        _response = self._raw_client.soft_delete_an_annotation(id, request_options=request_options)
        return _response.data

    def update_an_annotation(
        self,
        id: int,
        *,
        body: typing.Optional[str] = OMIT,
        tag: typing.Optional[PatchApiAnnotationsIdRequestTag] = OMIT,
        visibility: typing.Optional[PatchApiAnnotationsIdRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int

        body : typing.Optional[str]

        tag : typing.Optional[PatchApiAnnotationsIdRequestTag]

        visibility : typing.Optional[PatchApiAnnotationsIdRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.annotations.update_an_annotation(
            id=1000000,
        )
        """
        _response = self._raw_client.update_an_annotation(
            id, body=body, tag=tag, visibility=visibility, request_options=request_options
        )
        return _response.data


class AsyncAnnotationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAnnotationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAnnotationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAnnotationsClient
        """
        return self._raw_client

    async def list_annotations(
        self,
        *,
        app_id: typing.Optional[int] = None,
        visibility: typing.Optional[GetApiAnnotationsRequestVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiAnnotationsResponse:
        """
        Parameters
        ----------
        app_id : typing.Optional[int]
            Filter to one app.

        visibility : typing.Optional[GetApiAnnotationsRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiAnnotationsResponse
            Annotation list.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.annotations.list_annotations()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_annotations(
            app_id=app_id, visibility=visibility, request_options=request_options
        )
        return _response.data

    async def create_an_annotation(
        self,
        *,
        app_id: int,
        body: str,
        tag: PostApiAnnotationsRequestTag,
        visibility: PostApiAnnotationsRequestVisibility,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Annotation:
        """
        Parameters
        ----------
        app_id : int

        body : str

        tag : PostApiAnnotationsRequestTag

        visibility : PostApiAnnotationsRequestVisibility

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Annotation
            Created.

        Examples
        --------
        import asyncio

        from fern.annotations import (
            PostApiAnnotationsRequestTag,
            PostApiAnnotationsRequestVisibility,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.annotations.create_an_annotation(
                app_id=1000000,
                body="body",
                tag=PostApiAnnotationsRequestTag.CONCERN,
                visibility=PostApiAnnotationsRequestVisibility.EXPORT,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_an_annotation(
            app_id=app_id, body=body, tag=tag, visibility=visibility, request_options=request_options
        )
        return _response.data

    async def restore_a_soft_deleted_annotation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Used by the 30-second undo affordance.

        Parameters
        ----------
        id : int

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.annotations.restore_a_soft_deleted_annotation(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_a_soft_deleted_annotation(id, request_options=request_options)
        return _response.data

    async def soft_delete_an_annotation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Marks the annotation deleted. A 30-second undo window is enforced client-side; after that it stays soft-deleted.

        Parameters
        ----------
        id : int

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.annotations.soft_delete_an_annotation(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.soft_delete_an_annotation(id, request_options=request_options)
        return _response.data

    async def update_an_annotation(
        self,
        id: int,
        *,
        body: typing.Optional[str] = OMIT,
        tag: typing.Optional[PatchApiAnnotationsIdRequestTag] = OMIT,
        visibility: typing.Optional[PatchApiAnnotationsIdRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int

        body : typing.Optional[str]

        tag : typing.Optional[PatchApiAnnotationsIdRequestTag]

        visibility : typing.Optional[PatchApiAnnotationsIdRequestVisibility]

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.annotations.update_an_annotation(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_an_annotation(
            id, body=body, tag=tag, visibility=visibility, request_options=request_options
        )
        return _response.data
