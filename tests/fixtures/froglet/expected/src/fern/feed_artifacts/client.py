

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.signed_artifact import SignedArtifact
from .raw_client import AsyncRawFeedArtifactsClient, RawFeedArtifactsClient
from .types.get_artifact_feed_response import GetArtifactFeedResponse


class FeedArtifactsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFeedArtifactsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFeedArtifactsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFeedArtifactsClient
        """
        return self._raw_client

    def get_artifact_feed(
        self,
        *,
        cursor: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetArtifactFeedResponse:
        """
        Returns a cursor-paginated feed of all artifacts written to this node's ledger (deals, quotes, receipts, offers, etc.). Use the `next_cursor` value from a response as the `cursor` parameter on the next request to page forward. When `has_more` is `false` you have reached the end of the feed.

        Parameters
        ----------
        cursor : typing.Optional[int]
            Opaque integer cursor from a previous response's `next_cursor` field. Omit (or pass `0`) to start from the beginning of the feed.

        limit : typing.Optional[int]
            Maximum number of artifacts per page. Server may apply a lower cap.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetArtifactFeedResponse
            Feed page.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.feed_artifacts.get_artifact_feed()
        """
        _response = self._raw_client.get_artifact_feed(cursor=cursor, limit=limit, request_options=request_options)
        return _response.data

    def get_artifact(
        self, artifact_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignedArtifact:
        """
        Returns the full signed artifact document identified by its SHA-256 hash. The hash is the `hash` field of the `SignedArtifact` envelope.

        Parameters
        ----------
        artifact_hash : str
            SHA-256 hex digest of the artifact (the `hash` field of the SignedArtifact).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignedArtifact
            Signed artifact.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.feed_artifacts.get_artifact(
            artifact_hash="artifact_hash",
        )
        """
        _response = self._raw_client.get_artifact(artifact_hash, request_options=request_options)
        return _response.data


class AsyncFeedArtifactsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFeedArtifactsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFeedArtifactsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFeedArtifactsClient
        """
        return self._raw_client

    async def get_artifact_feed(
        self,
        *,
        cursor: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetArtifactFeedResponse:
        """
        Returns a cursor-paginated feed of all artifacts written to this node's ledger (deals, quotes, receipts, offers, etc.). Use the `next_cursor` value from a response as the `cursor` parameter on the next request to page forward. When `has_more` is `false` you have reached the end of the feed.

        Parameters
        ----------
        cursor : typing.Optional[int]
            Opaque integer cursor from a previous response's `next_cursor` field. Omit (or pass `0`) to start from the beginning of the feed.

        limit : typing.Optional[int]
            Maximum number of artifacts per page. Server may apply a lower cap.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetArtifactFeedResponse
            Feed page.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.feed_artifacts.get_artifact_feed()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_artifact_feed(
            cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_artifact(
        self, artifact_hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SignedArtifact:
        """
        Returns the full signed artifact document identified by its SHA-256 hash. The hash is the `hash` field of the `SignedArtifact` envelope.

        Parameters
        ----------
        artifact_hash : str
            SHA-256 hex digest of the artifact (the `hash` field of the SignedArtifact).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SignedArtifact
            Signed artifact.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.feed_artifacts.get_artifact(
                artifact_hash="artifact_hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_artifact(artifact_hash, request_options=request_options)
        return _response.data
