

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.address import Address
from .types.collection import Collection
from .types.collection_id import CollectionId
from .types.collections import Collections
from .types.ownership import Ownership
from .types.ownership_id import OwnershipId
from .types.ownerships import Ownerships
from .types.royalties import Royalties
from .types.token import Token
from .types.token_id import TokenId
from .types.token_meta_data import TokenMetaData
from .types.tokens import Tokens

if typing.TYPE_CHECKING:
    from .activity_controller.client import ActivityControllerClient, AsyncActivityControllerClient
    from .general.client import AsyncGeneralClient, GeneralClient

OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)
        self._general: typing.Optional[GeneralClient] = None
        self._activity_controller: typing.Optional[ActivityControllerClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def get_all_tokens(
        self,
        *,
        offset: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tokens:
        """
        Returns all tokens

        Parameters
        ----------
        offset : typing.Optional[int]
            offset of the tokens to be returned from the first token.

        size : typing.Optional[int]
            The number of items to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tokens
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_all_tokens()
        """
        _response = self._raw_client.get_all_tokens(offset=offset, size=size, request_options=request_options)
        return _response.data

    def get_token_by_id(self, token_id: TokenId, *, request_options: typing.Optional[RequestOptions] = None) -> Token:
        """
        Returns Token by Id

        Parameters
        ----------
        token_id : TokenId
            Token Id has format `${creator_address}::${collection_name}::${token_name}`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Token
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_token_by_id(
            token_id="0x1::APE::LASER_APE",
        )
        """
        _response = self._raw_client.get_token_by_id(token_id, request_options=request_options)
        return _response.data

    def get_token_meta_data_by_id(
        self, token_id: TokenMetaData, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenMetaData:
        """
        Returns token metadata by Id

        Parameters
        ----------
        token_id : TokenMetaData
            Token Id has format `${creator_address}::${collection_name}::${token_name}`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenMetaData
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_token_meta_data_by_id(
            token_id="tokenId",
        )
        """
        _response = self._raw_client.get_token_meta_data_by_id(token_id, request_options=request_options)
        return _response.data

    def get_token_royalties_by_id(
        self, token_id: TokenId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Royalties:
        """
        Returns token royalty by tokenId

        Parameters
        ----------
        token_id : TokenId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Royalties
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_token_royalties_by_id(
            token_id="0x1::APE::LASER_APE",
        )
        """
        _response = self._raw_client.get_token_royalties_by_id(token_id, request_options=request_options)
        return _response.data

    def get_token_meta_data_by_ids(
        self,
        *,
        token_ids: typing.Optional[typing.Sequence[TokenId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenMetaData:
        """
        Returns Token MetaData by tokenIds

        Parameters
        ----------
        token_ids : typing.Optional[typing.Sequence[TokenId]]
            List of token Ids

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenMetaData
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_token_meta_data_by_ids(
            token_ids=["0x1::APE::LASER_APE", "0x1::APE::LASER_APE"],
        )
        """
        _response = self._raw_client.get_token_meta_data_by_ids(token_ids=token_ids, request_options=request_options)
        return _response.data

    def get_token_by_ids(
        self,
        *,
        token_ids: typing.Optional[typing.Sequence[TokenId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tokens:
        """
        Returns Tokens by tokenIds

        Parameters
        ----------
        token_ids : typing.Optional[typing.Sequence[TokenId]]
            List of token Ids

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tokens
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_token_by_ids(
            token_ids=["0x1::APE::LASER_APE", "0x1::APE::LASER_APE"],
        )
        """
        _response = self._raw_client.get_token_by_ids(token_ids=token_ids, request_options=request_options)
        return _response.data

    def get_all_ownerships(
        self,
        *,
        offset: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ownerships:
        """
        Returns all ownerships

        Parameters
        ----------
        offset : typing.Optional[int]
            offset of the ownership to be returned from the first ownership.

        size : typing.Optional[int]
            The number of items to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ownerships
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_all_ownerships()
        """
        _response = self._raw_client.get_all_ownerships(offset=offset, size=size, request_options=request_options)
        return _response.data

    def get_ownership_by_id(
        self, *, ownership_id: OwnershipId, request_options: typing.Optional[RequestOptions] = None
    ) -> Ownership:
        """
        Returns ownership by ownershipId

        Parameters
        ----------
        ownership_id : OwnershipId
            Ownership Id has the format of "${tokenID}::${ownerAddress}"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ownership
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_ownership_by_id(
            ownership_id="ownershipId",
        )
        """
        _response = self._raw_client.get_ownership_by_id(ownership_id=ownership_id, request_options=request_options)
        return _response.data

    def get_ownerships_by_owner(
        self, *, owner_address: Address, request_options: typing.Optional[RequestOptions] = None
    ) -> Ownership:
        """
        Returns ownership by owner address

        Parameters
        ----------
        owner_address : Address
            Address of owner in string format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ownership
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_ownerships_by_owner(
            owner_address="ownerAddress",
        )
        """
        _response = self._raw_client.get_ownerships_by_owner(
            owner_address=owner_address, request_options=request_options
        )
        return _response.data

    def get_ownerships_by_token(
        self,
        *,
        token_id: TokenId,
        offset: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ownerships:
        """
        Returns ownerships by token

        Parameters
        ----------
        token_id : TokenId
            TokenId, has format `${creator_address}::${collection_name}::${token_name}`

        offset : typing.Optional[int]
            offset from the first ownership to be returned

        size : typing.Optional[int]
            The number of tokens to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ownerships
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_ownerships_by_token(
            token_id="0x1::APE::LASER_APE",
        )
        """
        _response = self._raw_client.get_ownerships_by_token(
            token_id=token_id, offset=offset, size=size, request_options=request_options
        )
        return _response.data

    def get_ownerships_by_ids(
        self,
        *,
        ownership_ids: typing.Optional[typing.Sequence[OwnershipId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ownerships:
        """
        Returns Ownerships by ownershipIds

        Parameters
        ----------
        ownership_ids : typing.Optional[typing.Sequence[OwnershipId]]
            List of Ownership Ids

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ownerships
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_ownerships_by_ids(
            ownership_ids=["ownershipIds", "ownershipIds"],
        )
        """
        _response = self._raw_client.get_ownerships_by_ids(ownership_ids=ownership_ids, request_options=request_options)
        return _response.data

    def get_collection_by_id(
        self, collection_id: CollectionId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Collection:
        """
        Returns collection by collection id

        Parameters
        ----------
        collection_id : CollectionId
            Id of the collection. collectionId has the format of “${ownerAddress}::${collectionName}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Collection
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_collection_by_id(
            collection_id="0x1::my_awesome_collection",
        )
        """
        _response = self._raw_client.get_collection_by_id(collection_id, request_options=request_options)
        return _response.data

    def get_all_collections(
        self,
        *,
        offset: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Collections:
        """
        Returns all collections

        Parameters
        ----------
        offset : typing.Optional[int]
            offset of the collections to be returned from the first collection.

        size : typing.Optional[int]
            The number of items to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Collections
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_all_collections()
        """
        _response = self._raw_client.get_all_collections(offset=offset, size=size, request_options=request_options)
        return _response.data

    @property
    def general(self):
        if self._general is None:
            from .general.client import GeneralClient

            self._general = GeneralClient(client_wrapper=self._client_wrapper)
        return self._general

    @property
    def activity_controller(self):
        if self._activity_controller is None:
            from .activity_controller.client import ActivityControllerClient

            self._activity_controller = ActivityControllerClient(client_wrapper=self._client_wrapper)
        return self._activity_controller


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)
        self._general: typing.Optional[AsyncGeneralClient] = None
        self._activity_controller: typing.Optional[AsyncActivityControllerClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def get_all_tokens(
        self,
        *,
        offset: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tokens:
        """
        Returns all tokens

        Parameters
        ----------
        offset : typing.Optional[int]
            offset of the tokens to be returned from the first token.

        size : typing.Optional[int]
            The number of items to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tokens
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_all_tokens()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_tokens(offset=offset, size=size, request_options=request_options)
        return _response.data

    async def get_token_by_id(
        self, token_id: TokenId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Token:
        """
        Returns Token by Id

        Parameters
        ----------
        token_id : TokenId
            Token Id has format `${creator_address}::${collection_name}::${token_name}`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Token
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_token_by_id(
                token_id="0x1::APE::LASER_APE",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_token_by_id(token_id, request_options=request_options)
        return _response.data

    async def get_token_meta_data_by_id(
        self, token_id: TokenMetaData, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TokenMetaData:
        """
        Returns token metadata by Id

        Parameters
        ----------
        token_id : TokenMetaData
            Token Id has format `${creator_address}::${collection_name}::${token_name}`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenMetaData
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_token_meta_data_by_id(
                token_id="tokenId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_token_meta_data_by_id(token_id, request_options=request_options)
        return _response.data

    async def get_token_royalties_by_id(
        self, token_id: TokenId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Royalties:
        """
        Returns token royalty by tokenId

        Parameters
        ----------
        token_id : TokenId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Royalties
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_token_royalties_by_id(
                token_id="0x1::APE::LASER_APE",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_token_royalties_by_id(token_id, request_options=request_options)
        return _response.data

    async def get_token_meta_data_by_ids(
        self,
        *,
        token_ids: typing.Optional[typing.Sequence[TokenId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TokenMetaData:
        """
        Returns Token MetaData by tokenIds

        Parameters
        ----------
        token_ids : typing.Optional[typing.Sequence[TokenId]]
            List of token Ids

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TokenMetaData
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_token_meta_data_by_ids(
                token_ids=["0x1::APE::LASER_APE", "0x1::APE::LASER_APE"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_token_meta_data_by_ids(
            token_ids=token_ids, request_options=request_options
        )
        return _response.data

    async def get_token_by_ids(
        self,
        *,
        token_ids: typing.Optional[typing.Sequence[TokenId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tokens:
        """
        Returns Tokens by tokenIds

        Parameters
        ----------
        token_ids : typing.Optional[typing.Sequence[TokenId]]
            List of token Ids

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Tokens
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_token_by_ids(
                token_ids=["0x1::APE::LASER_APE", "0x1::APE::LASER_APE"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_token_by_ids(token_ids=token_ids, request_options=request_options)
        return _response.data

    async def get_all_ownerships(
        self,
        *,
        offset: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ownerships:
        """
        Returns all ownerships

        Parameters
        ----------
        offset : typing.Optional[int]
            offset of the ownership to be returned from the first ownership.

        size : typing.Optional[int]
            The number of items to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ownerships
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_all_ownerships()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_ownerships(offset=offset, size=size, request_options=request_options)
        return _response.data

    async def get_ownership_by_id(
        self, *, ownership_id: OwnershipId, request_options: typing.Optional[RequestOptions] = None
    ) -> Ownership:
        """
        Returns ownership by ownershipId

        Parameters
        ----------
        ownership_id : OwnershipId
            Ownership Id has the format of "${tokenID}::${ownerAddress}"

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ownership
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_ownership_by_id(
                ownership_id="ownershipId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ownership_by_id(
            ownership_id=ownership_id, request_options=request_options
        )
        return _response.data

    async def get_ownerships_by_owner(
        self, *, owner_address: Address, request_options: typing.Optional[RequestOptions] = None
    ) -> Ownership:
        """
        Returns ownership by owner address

        Parameters
        ----------
        owner_address : Address
            Address of owner in string format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ownership
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_ownerships_by_owner(
                owner_address="ownerAddress",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ownerships_by_owner(
            owner_address=owner_address, request_options=request_options
        )
        return _response.data

    async def get_ownerships_by_token(
        self,
        *,
        token_id: TokenId,
        offset: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ownerships:
        """
        Returns ownerships by token

        Parameters
        ----------
        token_id : TokenId
            TokenId, has format `${creator_address}::${collection_name}::${token_name}`

        offset : typing.Optional[int]
            offset from the first ownership to be returned

        size : typing.Optional[int]
            The number of tokens to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ownerships
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_ownerships_by_token(
                token_id="0x1::APE::LASER_APE",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ownerships_by_token(
            token_id=token_id, offset=offset, size=size, request_options=request_options
        )
        return _response.data

    async def get_ownerships_by_ids(
        self,
        *,
        ownership_ids: typing.Optional[typing.Sequence[OwnershipId]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Ownerships:
        """
        Returns Ownerships by ownershipIds

        Parameters
        ----------
        ownership_ids : typing.Optional[typing.Sequence[OwnershipId]]
            List of Ownership Ids

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Ownerships
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_ownerships_by_ids(
                ownership_ids=["ownershipIds", "ownershipIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ownerships_by_ids(
            ownership_ids=ownership_ids, request_options=request_options
        )
        return _response.data

    async def get_collection_by_id(
        self, collection_id: CollectionId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Collection:
        """
        Returns collection by collection id

        Parameters
        ----------
        collection_id : CollectionId
            Id of the collection. collectionId has the format of “${ownerAddress}::${collectionName}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Collection
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_collection_by_id(
                collection_id="0x1::my_awesome_collection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_collection_by_id(collection_id, request_options=request_options)
        return _response.data

    async def get_all_collections(
        self,
        *,
        offset: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Collections:
        """
        Returns all collections

        Parameters
        ----------
        offset : typing.Optional[int]
            offset of the collections to be returned from the first collection.

        size : typing.Optional[int]
            The number of items to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Collections
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_all_collections()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_collections(
            offset=offset, size=size, request_options=request_options
        )
        return _response.data

    @property
    def general(self):
        if self._general is None:
            from .general.client import AsyncGeneralClient

            self._general = AsyncGeneralClient(client_wrapper=self._client_wrapper)
        return self._general

    @property
    def activity_controller(self):
        if self._activity_controller is None:
            from .activity_controller.client import AsyncActivityControllerClient

            self._activity_controller = AsyncActivityControllerClient(client_wrapper=self._client_wrapper)
        return self._activity_controller


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
