

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_batch_response import ApiResponseBatchResponse
from ..types.api_response_import_response import ApiResponseImportResponse
from ..types.api_response_link_response import ApiResponseLinkResponse
from ..types.api_response_message_response import ApiResponseMessageResponse
from ..types.api_response_post_new_link import ApiResponsePostNewLink
from ..types.api_response_stats_response import ApiResponseStatsResponse
from ..types.batch_update_item import BatchUpdateItem
from ..types.paginated_response_vec_link_response import PaginatedResponseVecLinkResponse
from ..types.post_new_link import PostNewLink
from .raw_client import AsyncRawLinksClient, RawLinksClient


OMIT = typing.cast(typing.Any, ...)


class LinksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLinksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLinksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLinksClient
        """
        return self._raw_client

    def list_links(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        created_after: typing.Optional[str] = None,
        created_before: typing.Optional[str] = None,
        only_expired: typing.Optional[bool] = None,
        only_active: typing.Optional[bool] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedResponseVecLinkResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        created_after : typing.Optional[str]

        created_before : typing.Optional[str]

        only_expired : typing.Optional[bool]

        only_active : typing.Optional[bool]

        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResponseVecLinkResponse
            Paginated short links

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.links.list_links()
        """
        _response = self._raw_client.list_links(
            page=page,
            page_size=page_size,
            created_after=created_after,
            created_before=created_before,
            only_expired=only_expired,
            only_active=only_active,
            search=search,
            request_options=request_options,
        )
        return _response.data

    def create_link(
        self,
        *,
        target: str,
        code: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        force: typing.Optional[bool] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponsePostNewLink:
        """
        Parameters
        ----------
        target : str

        code : typing.Optional[str]

        expires_at : typing.Optional[str]

        force : typing.Optional[bool]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePostNewLink
            Short link created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.links.create_link(
            target="target",
        )
        """
        _response = self._raw_client.create_link(
            target=target,
            code=code,
            expires_at=expires_at,
            force=force,
            password=password,
            request_options=request_options,
        )
        return _response.data

    def batch_create_links(
        self, *, links: typing.Sequence[PostNewLink], request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBatchResponse:
        """
        Parameters
        ----------
        links : typing.Sequence[PostNewLink]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBatchResponse
            Batch create result

        Examples
        --------
        from fern import FernApi, PostNewLink

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.links.batch_create_links(
            links=[
                PostNewLink(
                    target="target",
                )
            ],
        )
        """
        _response = self._raw_client.batch_create_links(links=links, request_options=request_options)
        return _response.data

    def batch_update_links(
        self, *, updates: typing.Sequence[BatchUpdateItem], request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBatchResponse:
        """
        Parameters
        ----------
        updates : typing.Sequence[BatchUpdateItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBatchResponse
            Batch update result

        Examples
        --------
        from fern import BatchUpdateItem, FernApi, PostNewLink

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.links.batch_update_links(
            updates=[
                BatchUpdateItem(
                    code="code",
                    payload=PostNewLink(
                        target="target",
                    ),
                )
            ],
        )
        """
        _response = self._raw_client.batch_update_links(updates=updates, request_options=request_options)
        return _response.data

    def batch_delete_links(
        self, *, codes: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBatchResponse:
        """
        Parameters
        ----------
        codes : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBatchResponse
            Batch delete result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.links.batch_delete_links(
            codes=["codes"],
        )
        """
        _response = self._raw_client.batch_delete_links(codes=codes, request_options=request_options)
        return _response.data

    def export_links(
        self,
        *,
        search: typing.Optional[str] = None,
        created_after: typing.Optional[str] = None,
        created_before: typing.Optional[str] = None,
        only_expired: typing.Optional[bool] = None,
        only_active: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        created_after : typing.Optional[str]

        created_before : typing.Optional[str]

        only_expired : typing.Optional[bool]

        only_active : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Short links CSV export

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.links.export_links()
        """
        _response = self._raw_client.export_links(
            search=search,
            created_after=created_after,
            created_before=created_before,
            only_expired=only_expired,
            only_active=only_active,
            request_options=request_options,
        )
        return _response.data

    def import_links(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseImportResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseImportResponse
            Import result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.links.import_links()
        """
        _response = self._raw_client.import_links(request_options=request_options)
        return _response.data

    def get_link(
        self, code: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseLinkResponse:
        """
        Parameters
        ----------
        code : str
            Short code

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseLinkResponse
            Short link

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.links.get_link(
            code="code",
        )
        """
        _response = self._raw_client.get_link(code, request_options=request_options)
        return _response.data

    def update_link(
        self,
        code_: str,
        *,
        target: str,
        code: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        force: typing.Optional[bool] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponsePostNewLink:
        """
        Parameters
        ----------
        code_ : str
            Short code

        target : str

        code : typing.Optional[str]

        expires_at : typing.Optional[str]

        force : typing.Optional[bool]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePostNewLink
            Short link updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.links.update_link(
            code_="code",
            target="target",
        )
        """
        _response = self._raw_client.update_link(
            code_,
            target=target,
            code=code,
            expires_at=expires_at,
            force=force,
            password=password,
            request_options=request_options,
        )
        return _response.data

    def delete_link(
        self, code: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMessageResponse:
        """
        Parameters
        ----------
        code : str
            Short code

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMessageResponse
            Short link deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.links.delete_link(
            code="code",
        )
        """
        _response = self._raw_client.delete_link(code, request_options=request_options)
        return _response.data

    def get_link_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiResponseStatsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseStatsResponse
            Link statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.links.get_link_stats()
        """
        _response = self._raw_client.get_link_stats(request_options=request_options)
        return _response.data


class AsyncLinksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLinksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLinksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLinksClient
        """
        return self._raw_client

    async def list_links(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        created_after: typing.Optional[str] = None,
        created_before: typing.Optional[str] = None,
        only_expired: typing.Optional[bool] = None,
        only_active: typing.Optional[bool] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedResponseVecLinkResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        created_after : typing.Optional[str]

        created_before : typing.Optional[str]

        only_expired : typing.Optional[bool]

        only_active : typing.Optional[bool]

        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResponseVecLinkResponse
            Paginated short links

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.links.list_links()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_links(
            page=page,
            page_size=page_size,
            created_after=created_after,
            created_before=created_before,
            only_expired=only_expired,
            only_active=only_active,
            search=search,
            request_options=request_options,
        )
        return _response.data

    async def create_link(
        self,
        *,
        target: str,
        code: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        force: typing.Optional[bool] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponsePostNewLink:
        """
        Parameters
        ----------
        target : str

        code : typing.Optional[str]

        expires_at : typing.Optional[str]

        force : typing.Optional[bool]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePostNewLink
            Short link created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.links.create_link(
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_link(
            target=target,
            code=code,
            expires_at=expires_at,
            force=force,
            password=password,
            request_options=request_options,
        )
        return _response.data

    async def batch_create_links(
        self, *, links: typing.Sequence[PostNewLink], request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBatchResponse:
        """
        Parameters
        ----------
        links : typing.Sequence[PostNewLink]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBatchResponse
            Batch create result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PostNewLink

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.links.batch_create_links(
                links=[
                    PostNewLink(
                        target="target",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_create_links(links=links, request_options=request_options)
        return _response.data

    async def batch_update_links(
        self, *, updates: typing.Sequence[BatchUpdateItem], request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBatchResponse:
        """
        Parameters
        ----------
        updates : typing.Sequence[BatchUpdateItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBatchResponse
            Batch update result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, BatchUpdateItem, PostNewLink

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.links.batch_update_links(
                updates=[
                    BatchUpdateItem(
                        code="code",
                        payload=PostNewLink(
                            target="target",
                        ),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_update_links(updates=updates, request_options=request_options)
        return _response.data

    async def batch_delete_links(
        self, *, codes: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseBatchResponse:
        """
        Parameters
        ----------
        codes : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseBatchResponse
            Batch delete result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.links.batch_delete_links(
                codes=["codes"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_delete_links(codes=codes, request_options=request_options)
        return _response.data

    async def export_links(
        self,
        *,
        search: typing.Optional[str] = None,
        created_after: typing.Optional[str] = None,
        created_before: typing.Optional[str] = None,
        only_expired: typing.Optional[bool] = None,
        only_active: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        created_after : typing.Optional[str]

        created_before : typing.Optional[str]

        only_expired : typing.Optional[bool]

        only_active : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Short links CSV export

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.links.export_links()


        asyncio.run(main())
        """
        _response = await self._raw_client.export_links(
            search=search,
            created_after=created_after,
            created_before=created_before,
            only_expired=only_expired,
            only_active=only_active,
            request_options=request_options,
        )
        return _response.data

    async def import_links(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseImportResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseImportResponse
            Import result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.links.import_links()


        asyncio.run(main())
        """
        _response = await self._raw_client.import_links(request_options=request_options)
        return _response.data

    async def get_link(
        self, code: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseLinkResponse:
        """
        Parameters
        ----------
        code : str
            Short code

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseLinkResponse
            Short link

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.links.get_link(
                code="code",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_link(code, request_options=request_options)
        return _response.data

    async def update_link(
        self,
        code_: str,
        *,
        target: str,
        code: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        force: typing.Optional[bool] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponsePostNewLink:
        """
        Parameters
        ----------
        code_ : str
            Short code

        target : str

        code : typing.Optional[str]

        expires_at : typing.Optional[str]

        force : typing.Optional[bool]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponsePostNewLink
            Short link updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.links.update_link(
                code_="code",
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_link(
            code_,
            target=target,
            code=code,
            expires_at=expires_at,
            force=force,
            password=password,
            request_options=request_options,
        )
        return _response.data

    async def delete_link(
        self, code: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseMessageResponse:
        """
        Parameters
        ----------
        code : str
            Short code

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseMessageResponse
            Short link deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.links.delete_link(
                code="code",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_link(code, request_options=request_options)
        return _response.data

    async def get_link_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseStatsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseStatsResponse
            Link statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.links.get_link_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_link_stats(request_options=request_options)
        return _response.data
