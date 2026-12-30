

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.bytes import Bytes
from .types.chain_entry_record import ChainEntryRecord
from .types.get_query_id_chain_name_response import GetQueryIdChainNameResponse
from .types.get_query_id_chain_response import GetQueryIdChainResponse
from .types.get_query_id_data_entry_hash_response import GetQueryIdDataEntryHashResponse
from .types.get_query_id_data_index_index_response import GetQueryIdDataIndexIndexResponse
from .types.get_query_id_data_response import GetQueryIdDataResponse
from .types.get_query_id_directory_response import GetQueryIdDirectoryResponse
from .types.get_query_id_pending_response import GetQueryIdPendingResponse
from .types.get_query_id_response import GetQueryIdResponse
from .types.get_search_id_public_key_value_request_value import GetSearchIdPublicKeyValueRequestValue
from .types.hash import Hash
from .types.message import Message
from .types.post_v3request_jsonrpc import PostV3RequestJsonrpc
from .types.post_v3request_method import PostV3RequestMethod
from .types.post_v3request_params import PostV3RequestParams
from .types.post_v3response import PostV3Response
from .types.signature import Signature
from .types.signature_type import SignatureType
from .types.transaction import Transaction
from .types.url import Url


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

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def query_an_account_or_message(
        self,
        id: Url,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQueryIdResponse:
        """
        Parameters
        ----------
        id : Url
            The ID of the account or message

        include_receipt : typing.Optional[bool]
            Whether to include a receipt

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_an_account_or_message(
            id="id",
        )
        """
        _response = self._raw_client.query_an_account_or_message(
            id, include_receipt=include_receipt, request_options=request_options
        )
        return _response.data

    def query_an_account_or_messages_chains(
        self, id: Url, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetQueryIdChainResponse:
        """
        Parameters
        ----------
        id : Url
            The ID of the account or message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdChainResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_an_account_or_messages_chains(
            id="id",
        )
        """
        _response = self._raw_client.query_an_account_or_messages_chains(id, request_options=request_options)
        return _response.data

    def query_an_accounts_chain(
        self,
        id: Url,
        name: str,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQueryIdChainNameResponse:
        """
        Queries the state or range of entries of the given chain

        Parameters
        ----------
        id : Url
            The account ID

        name : str
            The chain name

        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        expand : typing.Optional[bool]
            Whether to resolve chain values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdChainNameResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_an_accounts_chain(
            id="id",
            name="name",
        )
        """
        _response = self._raw_client.query_an_accounts_chain(
            id, name, start=start, count=count, from_end=from_end, expand=expand, request_options=request_options
        )
        return _response.data

    def query_a_chain_entry_by_index(
        self,
        id: Url,
        name: str,
        index: float,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChainEntryRecord:
        """
        Parameters
        ----------
        id : Url
            The account ID

        name : str
            The chain name

        index : float
            The entry index

        include_receipt : typing.Optional[bool]
            Whether to include a receipt

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChainEntryRecord
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_a_chain_entry_by_index(
            id="id",
            name="name",
            index=1.1,
        )
        """
        _response = self._raw_client.query_a_chain_entry_by_index(
            id, name, index, include_receipt=include_receipt, request_options=request_options
        )
        return _response.data

    def look_up_a_chain_entry_by_value(
        self,
        id: Url,
        name: str,
        value: Bytes,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChainEntryRecord:
        """
        Parameters
        ----------
        id : Url
            The account ID

        name : str
            The chain name

        value : Bytes
            The entry value

        include_receipt : typing.Optional[bool]
            Whether to include a receipt

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChainEntryRecord
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.look_up_a_chain_entry_by_value(
            id="id",
            name="name",
            value="value",
        )
        """
        _response = self._raw_client.look_up_a_chain_entry_by_value(
            id, name, value, include_receipt=include_receipt, request_options=request_options
        )
        return _response.data

    def query_a_data_account(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQueryIdDataResponse:
        """
        Queries the latest entry or a range of entries of the given data account

        Parameters
        ----------
        id : Url
            The account ID

        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        expand : typing.Optional[bool]
            Whether to resolve chain values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdDataResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_a_data_account(
            id="id",
        )
        """
        _response = self._raw_client.query_a_data_account(
            id, start=start, count=count, from_end=from_end, expand=expand, request_options=request_options
        )
        return _response.data

    def query_a_data_entry_by_index(
        self, id: Url, index: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetQueryIdDataIndexIndexResponse:
        """
        Parameters
        ----------
        id : Url
            The account ID

        index : float
            The entry index

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdDataIndexIndexResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_a_data_entry_by_index(
            id="id",
            index=1.1,
        )
        """
        _response = self._raw_client.query_a_data_entry_by_index(id, index, request_options=request_options)
        return _response.data

    def look_up_a_data_entry_by_hash(
        self, id: Url, hash: Hash, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetQueryIdDataEntryHashResponse:
        """
        Parameters
        ----------
        id : Url
            The account ID

        hash : Hash
            The entry hash

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdDataEntryHashResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.look_up_a_data_entry_by_hash(
            id="id",
            hash="hash",
        )
        """
        _response = self._raw_client.look_up_a_data_entry_by_hash(id, hash, request_options=request_options)
        return _response.data

    def query_an_identitys_directory_entries(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQueryIdDirectoryResponse:
        """
        Parameters
        ----------
        id : Url
            The account ID

        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        expand : typing.Optional[bool]
            Whether to resolve accounts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdDirectoryResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_an_identitys_directory_entries(
            id="id",
        )
        """
        _response = self._raw_client.query_an_identitys_directory_entries(
            id, start=start, count=count, from_end=from_end, expand=expand, request_options=request_options
        )
        return _response.data

    def query_an_accounts_pending_transactions(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQueryIdPendingResponse:
        """
        Parameters
        ----------
        id : Url
            The account ID

        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        expand : typing.Optional[bool]
            Whether to resolve transactions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdPendingResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_an_accounts_pending_transactions(
            id="id",
        )
        """
        _response = self._raw_client.query_an_accounts_pending_transactions(
            id, start=start, count=count, from_end=from_end, expand=expand, request_options=request_options
        )
        return _response.data

    def list_minor_blocks(
        self,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        omit_empty : typing.Optional[bool]
            Whether to omit or include empty blocks

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.list_minor_blocks()
        """
        _response = self._raw_client.list_minor_blocks(
            start=start, count=count, from_end=from_end, omit_empty=omit_empty, request_options=request_options
        )
        return _response.data

    def list_major_blocks(
        self,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        omit_empty : typing.Optional[bool]
            Whether to omit or include empty blocks

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.list_major_blocks()
        """
        _response = self._raw_client.list_major_blocks(
            start=start, count=count, from_end=from_end, omit_empty=omit_empty, request_options=request_options
        )
        return _response.data

    def query_a_minor_block(
        self,
        index: float,
        *,
        entry_start: typing.Optional[float] = None,
        entry_count: typing.Optional[float] = None,
        entry_from_end: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        index : float
            The minor block index

        entry_start : typing.Optional[float]
            The start of the entry range

        entry_count : typing.Optional[float]
            The size of the entry range

        entry_from_end : typing.Optional[bool]
            Whether to start querying entries from the beginning or end

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_a_minor_block(
            index=1.1,
        )
        """
        _response = self._raw_client.query_a_minor_block(
            index,
            entry_start=entry_start,
            entry_count=entry_count,
            entry_from_end=entry_from_end,
            request_options=request_options,
        )
        return _response.data

    def query_a_major_block(
        self,
        index: float,
        *,
        minor_start: typing.Optional[float] = None,
        minor_count: typing.Optional[float] = None,
        minor_from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        index : float
            The major block index

        minor_start : typing.Optional[float]
            The start of the minor block range

        minor_count : typing.Optional[float]
            The size of the minor block range

        minor_from_end : typing.Optional[bool]
            Whether to start querying minor blocks from the beginning or end

        omit_empty : typing.Optional[bool]
            Whether to omit or include empty blocks

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_a_major_block(
            index=1.1,
        )
        """
        _response = self._raw_client.query_a_major_block(
            index,
            minor_start=minor_start,
            minor_count=minor_count,
            minor_from_end=minor_from_end,
            omit_empty=omit_empty,
            request_options=request_options,
        )
        return _response.data

    def search_an_account_for_an_anchor(
        self,
        id: Url,
        value: Hash,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : Url
            The account ID

        value : Hash
            The anchor value

        include_receipt : typing.Optional[bool]
            Whether to include a receipt

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.search_an_account_for_an_anchor(
            id="id",
            value="value",
        )
        """
        _response = self._raw_client.search_an_account_for_an_anchor(
            id, value, include_receipt=include_receipt, request_options=request_options
        )
        return _response.data

    def search_an_account_for_a_public_key(
        self,
        id: Url,
        value: GetSearchIdPublicKeyValueRequestValue,
        *,
        type: typing.Optional[SignatureType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : Url
            The account ID

        value : GetSearchIdPublicKeyValueRequestValue
            An address, public key, or public key hash

        type : typing.Optional[SignatureType]
            The type of the public key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.search_an_account_for_a_public_key(
            id="id",
            value="value",
        )
        """
        _response = self._raw_client.search_an_account_for_a_public_key(
            id, value, type=type, request_options=request_options
        )
        return _response.data

    def search_an_account_for_a_delegate(
        self, id: Url, value: Url, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : Url
            The account ID

        value : Url
            The delegate URL

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.search_an_account_for_a_delegate(
            id="id",
            value="value",
        )
        """
        _response = self._raw_client.search_an_account_for_a_delegate(id, value, request_options=request_options)
        return _response.data

    def submit_a_transaction(
        self,
        *,
        verify: typing.Optional[bool] = None,
        wait: typing.Optional[bool] = None,
        signatures: typing.Optional[typing.Sequence[Signature]] = OMIT,
        transaction: typing.Optional[typing.Sequence[Transaction]] = OMIT,
        messages: typing.Optional[typing.Sequence[Message]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        verify : typing.Optional[bool]
            Verify the envelope is well-formed

        wait : typing.Optional[bool]
            Block until the envelope has been submitted to or rejected by the consensus engine

        signatures : typing.Optional[typing.Sequence[Signature]]

        transaction : typing.Optional[typing.Sequence[Transaction]]

        messages : typing.Optional[typing.Sequence[Message]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.submit_a_transaction()
        """
        _response = self._raw_client.submit_a_transaction(
            verify=verify,
            wait=wait,
            signatures=signatures,
            transaction=transaction,
            messages=messages,
            request_options=request_options,
        )
        return _response.data

    def api_v3query(
        self,
        *,
        jsonrpc: typing.Optional[PostV3RequestJsonrpc] = OMIT,
        method: typing.Optional[PostV3RequestMethod] = OMIT,
        id: typing.Optional[int] = OMIT,
        params: typing.Optional[PostV3RequestParams] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostV3Response:
        """
        Parameters
        ----------
        jsonrpc : typing.Optional[PostV3RequestJsonrpc]

        method : typing.Optional[PostV3RequestMethod]

        id : typing.Optional[int]

        params : typing.Optional[PostV3RequestParams]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostV3Response
            OK

        Examples
        --------
        from fern import (
            FernApi,
            PostV3RequestJsonrpc,
            PostV3RequestMethod,
            PostV3RequestParams,
        )

        client = FernApi()
        client.api_v3query(
            jsonrpc=PostV3RequestJsonrpc.TWO0,
            method=PostV3RequestMethod.QUERY,
            id=1,
            params=PostV3RequestParams(
                scope="acc://accumulate.acme",
            ),
        )
        """
        _response = self._raw_client.api_v3query(
            jsonrpc=jsonrpc, method=method, id=id, params=params, request_options=request_options
        )
        return _response.data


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

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def query_an_account_or_message(
        self,
        id: Url,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQueryIdResponse:
        """
        Parameters
        ----------
        id : Url
            The ID of the account or message

        include_receipt : typing.Optional[bool]
            Whether to include a receipt

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_an_account_or_message(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_an_account_or_message(
            id, include_receipt=include_receipt, request_options=request_options
        )
        return _response.data

    async def query_an_account_or_messages_chains(
        self, id: Url, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetQueryIdChainResponse:
        """
        Parameters
        ----------
        id : Url
            The ID of the account or message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdChainResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_an_account_or_messages_chains(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_an_account_or_messages_chains(id, request_options=request_options)
        return _response.data

    async def query_an_accounts_chain(
        self,
        id: Url,
        name: str,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQueryIdChainNameResponse:
        """
        Queries the state or range of entries of the given chain

        Parameters
        ----------
        id : Url
            The account ID

        name : str
            The chain name

        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        expand : typing.Optional[bool]
            Whether to resolve chain values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdChainNameResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_an_accounts_chain(
                id="id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_an_accounts_chain(
            id, name, start=start, count=count, from_end=from_end, expand=expand, request_options=request_options
        )
        return _response.data

    async def query_a_chain_entry_by_index(
        self,
        id: Url,
        name: str,
        index: float,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChainEntryRecord:
        """
        Parameters
        ----------
        id : Url
            The account ID

        name : str
            The chain name

        index : float
            The entry index

        include_receipt : typing.Optional[bool]
            Whether to include a receipt

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChainEntryRecord
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_a_chain_entry_by_index(
                id="id",
                name="name",
                index=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_a_chain_entry_by_index(
            id, name, index, include_receipt=include_receipt, request_options=request_options
        )
        return _response.data

    async def look_up_a_chain_entry_by_value(
        self,
        id: Url,
        name: str,
        value: Bytes,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChainEntryRecord:
        """
        Parameters
        ----------
        id : Url
            The account ID

        name : str
            The chain name

        value : Bytes
            The entry value

        include_receipt : typing.Optional[bool]
            Whether to include a receipt

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChainEntryRecord
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.look_up_a_chain_entry_by_value(
                id="id",
                name="name",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.look_up_a_chain_entry_by_value(
            id, name, value, include_receipt=include_receipt, request_options=request_options
        )
        return _response.data

    async def query_a_data_account(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQueryIdDataResponse:
        """
        Queries the latest entry or a range of entries of the given data account

        Parameters
        ----------
        id : Url
            The account ID

        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        expand : typing.Optional[bool]
            Whether to resolve chain values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdDataResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_a_data_account(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_a_data_account(
            id, start=start, count=count, from_end=from_end, expand=expand, request_options=request_options
        )
        return _response.data

    async def query_a_data_entry_by_index(
        self, id: Url, index: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetQueryIdDataIndexIndexResponse:
        """
        Parameters
        ----------
        id : Url
            The account ID

        index : float
            The entry index

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdDataIndexIndexResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_a_data_entry_by_index(
                id="id",
                index=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_a_data_entry_by_index(id, index, request_options=request_options)
        return _response.data

    async def look_up_a_data_entry_by_hash(
        self, id: Url, hash: Hash, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetQueryIdDataEntryHashResponse:
        """
        Parameters
        ----------
        id : Url
            The account ID

        hash : Hash
            The entry hash

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdDataEntryHashResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.look_up_a_data_entry_by_hash(
                id="id",
                hash="hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.look_up_a_data_entry_by_hash(id, hash, request_options=request_options)
        return _response.data

    async def query_an_identitys_directory_entries(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQueryIdDirectoryResponse:
        """
        Parameters
        ----------
        id : Url
            The account ID

        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        expand : typing.Optional[bool]
            Whether to resolve accounts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdDirectoryResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_an_identitys_directory_entries(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_an_identitys_directory_entries(
            id, start=start, count=count, from_end=from_end, expand=expand, request_options=request_options
        )
        return _response.data

    async def query_an_accounts_pending_transactions(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetQueryIdPendingResponse:
        """
        Parameters
        ----------
        id : Url
            The account ID

        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        expand : typing.Optional[bool]
            Whether to resolve transactions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetQueryIdPendingResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_an_accounts_pending_transactions(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_an_accounts_pending_transactions(
            id, start=start, count=count, from_end=from_end, expand=expand, request_options=request_options
        )
        return _response.data

    async def list_minor_blocks(
        self,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        omit_empty : typing.Optional[bool]
            Whether to omit or include empty blocks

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
            await client.list_minor_blocks()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_minor_blocks(
            start=start, count=count, from_end=from_end, omit_empty=omit_empty, request_options=request_options
        )
        return _response.data

    async def list_major_blocks(
        self,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        start : typing.Optional[float]
            The start of the range

        count : typing.Optional[float]
            The size of the range

        from_end : typing.Optional[bool]
            Whether to start querying from the beginning or end

        omit_empty : typing.Optional[bool]
            Whether to omit or include empty blocks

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
            await client.list_major_blocks()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_major_blocks(
            start=start, count=count, from_end=from_end, omit_empty=omit_empty, request_options=request_options
        )
        return _response.data

    async def query_a_minor_block(
        self,
        index: float,
        *,
        entry_start: typing.Optional[float] = None,
        entry_count: typing.Optional[float] = None,
        entry_from_end: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        index : float
            The minor block index

        entry_start : typing.Optional[float]
            The start of the entry range

        entry_count : typing.Optional[float]
            The size of the entry range

        entry_from_end : typing.Optional[bool]
            Whether to start querying entries from the beginning or end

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
            await client.query_a_minor_block(
                index=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_a_minor_block(
            index,
            entry_start=entry_start,
            entry_count=entry_count,
            entry_from_end=entry_from_end,
            request_options=request_options,
        )
        return _response.data

    async def query_a_major_block(
        self,
        index: float,
        *,
        minor_start: typing.Optional[float] = None,
        minor_count: typing.Optional[float] = None,
        minor_from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        index : float
            The major block index

        minor_start : typing.Optional[float]
            The start of the minor block range

        minor_count : typing.Optional[float]
            The size of the minor block range

        minor_from_end : typing.Optional[bool]
            Whether to start querying minor blocks from the beginning or end

        omit_empty : typing.Optional[bool]
            Whether to omit or include empty blocks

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
            await client.query_a_major_block(
                index=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.query_a_major_block(
            index,
            minor_start=minor_start,
            minor_count=minor_count,
            minor_from_end=minor_from_end,
            omit_empty=omit_empty,
            request_options=request_options,
        )
        return _response.data

    async def search_an_account_for_an_anchor(
        self,
        id: Url,
        value: Hash,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : Url
            The account ID

        value : Hash
            The anchor value

        include_receipt : typing.Optional[bool]
            Whether to include a receipt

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
            await client.search_an_account_for_an_anchor(
                id="id",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_an_account_for_an_anchor(
            id, value, include_receipt=include_receipt, request_options=request_options
        )
        return _response.data

    async def search_an_account_for_a_public_key(
        self,
        id: Url,
        value: GetSearchIdPublicKeyValueRequestValue,
        *,
        type: typing.Optional[SignatureType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : Url
            The account ID

        value : GetSearchIdPublicKeyValueRequestValue
            An address, public key, or public key hash

        type : typing.Optional[SignatureType]
            The type of the public key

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
            await client.search_an_account_for_a_public_key(
                id="id",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_an_account_for_a_public_key(
            id, value, type=type, request_options=request_options
        )
        return _response.data

    async def search_an_account_for_a_delegate(
        self, id: Url, value: Url, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : Url
            The account ID

        value : Url
            The delegate URL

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
            await client.search_an_account_for_a_delegate(
                id="id",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_an_account_for_a_delegate(id, value, request_options=request_options)
        return _response.data

    async def submit_a_transaction(
        self,
        *,
        verify: typing.Optional[bool] = None,
        wait: typing.Optional[bool] = None,
        signatures: typing.Optional[typing.Sequence[Signature]] = OMIT,
        transaction: typing.Optional[typing.Sequence[Transaction]] = OMIT,
        messages: typing.Optional[typing.Sequence[Message]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        verify : typing.Optional[bool]
            Verify the envelope is well-formed

        wait : typing.Optional[bool]
            Block until the envelope has been submitted to or rejected by the consensus engine

        signatures : typing.Optional[typing.Sequence[Signature]]

        transaction : typing.Optional[typing.Sequence[Transaction]]

        messages : typing.Optional[typing.Sequence[Message]]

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
            await client.submit_a_transaction()


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_a_transaction(
            verify=verify,
            wait=wait,
            signatures=signatures,
            transaction=transaction,
            messages=messages,
            request_options=request_options,
        )
        return _response.data

    async def api_v3query(
        self,
        *,
        jsonrpc: typing.Optional[PostV3RequestJsonrpc] = OMIT,
        method: typing.Optional[PostV3RequestMethod] = OMIT,
        id: typing.Optional[int] = OMIT,
        params: typing.Optional[PostV3RequestParams] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostV3Response:
        """
        Parameters
        ----------
        jsonrpc : typing.Optional[PostV3RequestJsonrpc]

        method : typing.Optional[PostV3RequestMethod]

        id : typing.Optional[int]

        params : typing.Optional[PostV3RequestParams]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostV3Response
            OK

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            PostV3RequestJsonrpc,
            PostV3RequestMethod,
            PostV3RequestParams,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.api_v3query(
                jsonrpc=PostV3RequestJsonrpc.TWO0,
                method=PostV3RequestMethod.QUERY,
                id=1,
                params=PostV3RequestParams(
                    scope="acc://accumulate.acme",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.api_v3query(
            jsonrpc=jsonrpc, method=method, id=id, params=params, request_options=request_options
        )
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
