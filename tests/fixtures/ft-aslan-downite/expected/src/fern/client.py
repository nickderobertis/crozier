

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.download import Download
from .types.download_action_res_body import DownloadActionResBody
from .types.download_meta import DownloadMeta
from .types.download_req_body_content_layout import DownloadReqBodyContentLayout
from .types.download_torrent_request_content_layout import DownloadTorrentRequestContentLayout
from .types.downloads_total_speed_data import DownloadsTotalSpeedData
from .types.get_file_system_nodes_res_body import GetFileSystemNodesResBody
from .types.get_torrents_res_body import GetTorrentsResBody
from .types.torrent import Torrent
from .types.torrent_action_res_body import TorrentActionResBody
from .types.torrent_file_flat_tree_node import TorrentFileFlatTreeNode
from .types.torrent_meta import TorrentMeta
from .types.torrents_total_speed_data import TorrentsTotalSpeedData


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

    def get_downloads(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Download]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Download]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_downloads()
        """
        _response = self._raw_client.get_downloads(request_options=request_options)
        return _response.data

    def download(
        self,
        *,
        add_top_of_queue: bool,
        category: str,
        content_layout: DownloadReqBodyContentLayout,
        incomplete_save_path: str,
        is_incomplete_save_path_enabled: bool,
        name: str,
        overwrite: bool,
        save_path: str,
        start_download: bool,
        tags: typing.Sequence[str],
        url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Download:
        """
        Parameters
        ----------
        add_top_of_queue : bool

        category : str

        content_layout : DownloadReqBodyContentLayout

        incomplete_save_path : str

        is_incomplete_save_path_enabled : bool

        name : str

        overwrite : bool

        save_path : str

        start_download : bool

        tags : typing.Sequence[str]

        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Download
            OK

        Examples
        --------
        from fern import DownloadReqBodyContentLayout, FernApi

        client = FernApi()
        client.download(
            add_top_of_queue=True,
            category="category",
            content_layout=DownloadReqBodyContentLayout.ORIGINAL,
            incomplete_save_path="incompleteSavePath",
            is_incomplete_save_path_enabled=True,
            name="name",
            overwrite=True,
            save_path="savePath",
            start_download=True,
            tags=["tags"],
            url="url",
        )
        """
        _response = self._raw_client.download(
            add_top_of_queue=add_top_of_queue,
            category=category,
            content_layout=content_layout,
            incomplete_save_path=incomplete_save_path,
            is_incomplete_save_path_enabled=is_incomplete_save_path_enabled,
            name=name,
            overwrite=overwrite,
            save_path=save_path,
            start_download=start_download,
            tags=tags,
            url=url,
            request_options=request_options,
        )
        return _response.data

    def delete_download_with_files(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DownloadActionResBody:
        """
        Parameters
        ----------
        ids : typing.Sequence[int]

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadActionResBody
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_download_with_files(
            ids=[1000000],
        )
        """
        _response = self._raw_client.delete_download_with_files(ids=ids, schema=schema, request_options=request_options)
        return _response.data

    def get_download_meta(self, *, url: str, request_options: typing.Optional[RequestOptions] = None) -> DownloadMeta:
        """
        Parameters
        ----------
        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadMeta
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_download_meta(
            url="url",
        )
        """
        _response = self._raw_client.get_download_meta(url=url, request_options=request_options)
        return _response.data

    def get_new_file_name_for_path(
        self, *, file_name: str, save_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        file_name : str

        save_path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_new_file_name_for_path(
            file_name="fileName",
            save_path="savePath",
        )
        """
        _response = self._raw_client.get_new_file_name_for_path(
            file_name=file_name, save_path=save_path, request_options=request_options
        )
        return _response.data

    def pause_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DownloadActionResBody:
        """
        Parameters
        ----------
        ids : typing.Sequence[int]

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadActionResBody
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.pause_download(
            ids=[1000000],
        )
        """
        _response = self._raw_client.pause_download(ids=ids, schema=schema, request_options=request_options)
        return _response.data

    def remove_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DownloadActionResBody:
        """
        Parameters
        ----------
        ids : typing.Sequence[int]

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadActionResBody
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.remove_download(
            ids=[1000000],
        )
        """
        _response = self._raw_client.remove_download(ids=ids, schema=schema, request_options=request_options)
        return _response.data

    def resume_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DownloadActionResBody:
        """
        Parameters
        ----------
        ids : typing.Sequence[int]

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadActionResBody
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.resume_download(
            ids=[1000000],
        )
        """
        _response = self._raw_client.resume_download(ids=ids, schema=schema, request_options=request_options)
        return _response.data

    def get_downloads_total_speed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DownloadsTotalSpeedData:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadsTotalSpeedData
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_downloads_total_speed()
        """
        _response = self._raw_client.get_downloads_total_speed(request_options=request_options)
        return _response.data

    def get_download(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Download:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Download
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_download(
            id="id",
        )
        """
        _response = self._raw_client.get_download(id, request_options=request_options)
        return _response.data

    def get_torrent_meta_info_with_file(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TorrentMeta:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentMeta
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_torrent_meta_info_with_file()
        """
        _response = self._raw_client.get_torrent_meta_info_with_file(request_options=request_options)
        return _response.data

    def get_torrent_meta_info_with_magnet(
        self, *, magnet: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TorrentMeta:
        """
        Parameters
        ----------
        magnet : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentMeta
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_torrent_meta_info_with_magnet(
            magnet="magnet",
        )
        """
        _response = self._raw_client.get_torrent_meta_info_with_magnet(magnet=magnet, request_options=request_options)
        return _response.data

    def get_file_system_nodes(
        self, *, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFileSystemNodesResBody:
        """
        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFileSystemNodesResBody
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_file_system_nodes(
            path="path",
        )
        """
        _response = self._raw_client.get_file_system_nodes(path=path, request_options=request_options)
        return _response.data

    def add_save_path(self, *, request: str, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.add_save_path(
            request="string",
        )
        """
        _response = self._raw_client.add_save_path(request=request, request_options=request_options)
        return _response.data

    def get_save_paths(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_save_paths()
        """
        _response = self._raw_client.get_save_paths(request_options=request_options)
        return _response.data

    def get_all_torrents(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetTorrentsResBody:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTorrentsResBody
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_all_torrents()
        """
        _response = self._raw_client.get_all_torrents(request_options=request_options)
        return _response.data

    def download_torrent(
        self,
        *,
        add_top_of_queue: bool,
        content_layout: DownloadTorrentRequestContentLayout,
        download_sequentially: bool,
        files: typing.List[TorrentFileFlatTreeNode],
        is_incomplete_save_path_enabled: bool,
        magnet: str,
        save_path: str,
        skip_hash_check: bool,
        start_torrent: bool,
        schema: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        incomplete_save_path: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.List[str]] = OMIT,
        torrent_file: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Torrent:
        """
        Parameters
        ----------
        add_top_of_queue : bool

        content_layout : DownloadTorrentRequestContentLayout

        download_sequentially : bool

        files : typing.List[TorrentFileFlatTreeNode]

        is_incomplete_save_path_enabled : bool

        magnet : str

        save_path : str

        skip_hash_check : bool

        start_torrent : bool

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        category : typing.Optional[str]

        incomplete_save_path : typing.Optional[str]

        tags : typing.Optional[typing.List[str]]

        torrent_file : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Torrent
            OK

        Examples
        --------
        from fern import (
            DownloadTorrentRequestContentLayout,
            FernApi,
            TorrentFileFlatTreeNode,
            TorrentFileFlatTreeNodePriority,
        )

        client = FernApi()
        client.download_torrent(
            add_top_of_queue=True,
            content_layout=DownloadTorrentRequestContentLayout.ORIGINAL,
            download_sequentially=True,
            files=[
                TorrentFileFlatTreeNode(
                    name="name",
                    path="path",
                    priority=TorrentFileFlatTreeNodePriority.NONE,
                )
            ],
            is_incomplete_save_path_enabled=True,
            magnet="magnet",
            save_path="savePath",
            skip_hash_check=True,
            start_torrent=True,
        )
        """
        _response = self._raw_client.download_torrent(
            add_top_of_queue=add_top_of_queue,
            content_layout=content_layout,
            download_sequentially=download_sequentially,
            files=files,
            is_incomplete_save_path_enabled=is_incomplete_save_path_enabled,
            magnet=magnet,
            save_path=save_path,
            skip_hash_check=skip_hash_check,
            start_torrent=start_torrent,
            schema=schema,
            category=category,
            incomplete_save_path=incomplete_save_path,
            tags=tags,
            torrent_file=torrent_file,
            request_options=request_options,
        )
        return _response.data

    def delete_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TorrentActionResBody:
        """
        Parameters
        ----------
        info_hashes : typing.Sequence[str]
            Hashes of torrents

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentActionResBody
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_torrent(
            info_hashes=["2b66980093bc11806fab50cb3cb41835b95a0362"],
        )
        """
        _response = self._raw_client.delete_torrent(
            info_hashes=info_hashes, schema=schema, request_options=request_options
        )
        return _response.data

    def pause_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TorrentActionResBody:
        """
        Parameters
        ----------
        info_hashes : typing.Sequence[str]
            Hashes of torrents

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentActionResBody
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.pause_torrent(
            info_hashes=["2b66980093bc11806fab50cb3cb41835b95a0362"],
        )
        """
        _response = self._raw_client.pause_torrent(
            info_hashes=info_hashes, schema=schema, request_options=request_options
        )
        return _response.data

    def remove_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TorrentActionResBody:
        """
        Parameters
        ----------
        info_hashes : typing.Sequence[str]
            Hashes of torrents

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentActionResBody
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.remove_torrent(
            info_hashes=["2b66980093bc11806fab50cb3cb41835b95a0362"],
        )
        """
        _response = self._raw_client.remove_torrent(
            info_hashes=info_hashes, schema=schema, request_options=request_options
        )
        return _response.data

    def resume_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TorrentActionResBody:
        """
        Parameters
        ----------
        info_hashes : typing.Sequence[str]
            Hashes of torrents

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentActionResBody
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.resume_torrent(
            info_hashes=["2b66980093bc11806fab50cb3cb41835b95a0362"],
        )
        """
        _response = self._raw_client.resume_torrent(
            info_hashes=info_hashes, schema=schema, request_options=request_options
        )
        return _response.data

    def get_torrents_total_speed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TorrentsTotalSpeedData:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentsTotalSpeedData
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_torrents_total_speed()
        """
        _response = self._raw_client.get_torrents_total_speed(request_options=request_options)
        return _response.data

    def get_torrent(self, infohash: str, *, request_options: typing.Optional[RequestOptions] = None) -> Torrent:
        """
        Parameters
        ----------
        infohash : str
            Infohash of the torrent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Torrent
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_torrent(
            infohash="2b66980093bc11806fab50cb3cb41835b95a0362",
        )
        """
        _response = self._raw_client.get_torrent(infohash, request_options=request_options)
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

    async def get_downloads(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Download]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Download]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_downloads()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_downloads(request_options=request_options)
        return _response.data

    async def download(
        self,
        *,
        add_top_of_queue: bool,
        category: str,
        content_layout: DownloadReqBodyContentLayout,
        incomplete_save_path: str,
        is_incomplete_save_path_enabled: bool,
        name: str,
        overwrite: bool,
        save_path: str,
        start_download: bool,
        tags: typing.Sequence[str],
        url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Download:
        """
        Parameters
        ----------
        add_top_of_queue : bool

        category : str

        content_layout : DownloadReqBodyContentLayout

        incomplete_save_path : str

        is_incomplete_save_path_enabled : bool

        name : str

        overwrite : bool

        save_path : str

        start_download : bool

        tags : typing.Sequence[str]

        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Download
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, DownloadReqBodyContentLayout

        client = AsyncFernApi()


        async def main() -> None:
            await client.download(
                add_top_of_queue=True,
                category="category",
                content_layout=DownloadReqBodyContentLayout.ORIGINAL,
                incomplete_save_path="incompleteSavePath",
                is_incomplete_save_path_enabled=True,
                name="name",
                overwrite=True,
                save_path="savePath",
                start_download=True,
                tags=["tags"],
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download(
            add_top_of_queue=add_top_of_queue,
            category=category,
            content_layout=content_layout,
            incomplete_save_path=incomplete_save_path,
            is_incomplete_save_path_enabled=is_incomplete_save_path_enabled,
            name=name,
            overwrite=overwrite,
            save_path=save_path,
            start_download=start_download,
            tags=tags,
            url=url,
            request_options=request_options,
        )
        return _response.data

    async def delete_download_with_files(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DownloadActionResBody:
        """
        Parameters
        ----------
        ids : typing.Sequence[int]

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadActionResBody
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_download_with_files(
                ids=[1000000],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_download_with_files(
            ids=ids, schema=schema, request_options=request_options
        )
        return _response.data

    async def get_download_meta(
        self, *, url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DownloadMeta:
        """
        Parameters
        ----------
        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadMeta
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_download_meta(
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_download_meta(url=url, request_options=request_options)
        return _response.data

    async def get_new_file_name_for_path(
        self, *, file_name: str, save_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        file_name : str

        save_path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_new_file_name_for_path(
                file_name="fileName",
                save_path="savePath",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_new_file_name_for_path(
            file_name=file_name, save_path=save_path, request_options=request_options
        )
        return _response.data

    async def pause_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DownloadActionResBody:
        """
        Parameters
        ----------
        ids : typing.Sequence[int]

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadActionResBody
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.pause_download(
                ids=[1000000],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_download(ids=ids, schema=schema, request_options=request_options)
        return _response.data

    async def remove_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DownloadActionResBody:
        """
        Parameters
        ----------
        ids : typing.Sequence[int]

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadActionResBody
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.remove_download(
                ids=[1000000],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_download(ids=ids, schema=schema, request_options=request_options)
        return _response.data

    async def resume_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DownloadActionResBody:
        """
        Parameters
        ----------
        ids : typing.Sequence[int]

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadActionResBody
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.resume_download(
                ids=[1000000],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_download(ids=ids, schema=schema, request_options=request_options)
        return _response.data

    async def get_downloads_total_speed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DownloadsTotalSpeedData:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DownloadsTotalSpeedData
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_downloads_total_speed()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_downloads_total_speed(request_options=request_options)
        return _response.data

    async def get_download(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Download:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Download
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_download(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_download(id, request_options=request_options)
        return _response.data

    async def get_torrent_meta_info_with_file(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TorrentMeta:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentMeta
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_torrent_meta_info_with_file()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_torrent_meta_info_with_file(request_options=request_options)
        return _response.data

    async def get_torrent_meta_info_with_magnet(
        self, *, magnet: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TorrentMeta:
        """
        Parameters
        ----------
        magnet : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentMeta
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_torrent_meta_info_with_magnet(
                magnet="magnet",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_torrent_meta_info_with_magnet(
            magnet=magnet, request_options=request_options
        )
        return _response.data

    async def get_file_system_nodes(
        self, *, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetFileSystemNodesResBody:
        """
        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFileSystemNodesResBody
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_file_system_nodes(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_file_system_nodes(path=path, request_options=request_options)
        return _response.data

    async def add_save_path(self, *, request: str, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.add_save_path(
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_save_path(request=request, request_options=request_options)
        return _response.data

    async def get_save_paths(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_save_paths()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_save_paths(request_options=request_options)
        return _response.data

    async def get_all_torrents(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetTorrentsResBody:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTorrentsResBody
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_all_torrents()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_torrents(request_options=request_options)
        return _response.data

    async def download_torrent(
        self,
        *,
        add_top_of_queue: bool,
        content_layout: DownloadTorrentRequestContentLayout,
        download_sequentially: bool,
        files: typing.List[TorrentFileFlatTreeNode],
        is_incomplete_save_path_enabled: bool,
        magnet: str,
        save_path: str,
        skip_hash_check: bool,
        start_torrent: bool,
        schema: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        incomplete_save_path: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.List[str]] = OMIT,
        torrent_file: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Torrent:
        """
        Parameters
        ----------
        add_top_of_queue : bool

        content_layout : DownloadTorrentRequestContentLayout

        download_sequentially : bool

        files : typing.List[TorrentFileFlatTreeNode]

        is_incomplete_save_path_enabled : bool

        magnet : str

        save_path : str

        skip_hash_check : bool

        start_torrent : bool

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        category : typing.Optional[str]

        incomplete_save_path : typing.Optional[str]

        tags : typing.Optional[typing.List[str]]

        torrent_file : typing.Optional[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Torrent
            OK

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            DownloadTorrentRequestContentLayout,
            TorrentFileFlatTreeNode,
            TorrentFileFlatTreeNodePriority,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.download_torrent(
                add_top_of_queue=True,
                content_layout=DownloadTorrentRequestContentLayout.ORIGINAL,
                download_sequentially=True,
                files=[
                    TorrentFileFlatTreeNode(
                        name="name",
                        path="path",
                        priority=TorrentFileFlatTreeNodePriority.NONE,
                    )
                ],
                is_incomplete_save_path_enabled=True,
                magnet="magnet",
                save_path="savePath",
                skip_hash_check=True,
                start_torrent=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_torrent(
            add_top_of_queue=add_top_of_queue,
            content_layout=content_layout,
            download_sequentially=download_sequentially,
            files=files,
            is_incomplete_save_path_enabled=is_incomplete_save_path_enabled,
            magnet=magnet,
            save_path=save_path,
            skip_hash_check=skip_hash_check,
            start_torrent=start_torrent,
            schema=schema,
            category=category,
            incomplete_save_path=incomplete_save_path,
            tags=tags,
            torrent_file=torrent_file,
            request_options=request_options,
        )
        return _response.data

    async def delete_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TorrentActionResBody:
        """
        Parameters
        ----------
        info_hashes : typing.Sequence[str]
            Hashes of torrents

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentActionResBody
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_torrent(
                info_hashes=["2b66980093bc11806fab50cb3cb41835b95a0362"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_torrent(
            info_hashes=info_hashes, schema=schema, request_options=request_options
        )
        return _response.data

    async def pause_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TorrentActionResBody:
        """
        Parameters
        ----------
        info_hashes : typing.Sequence[str]
            Hashes of torrents

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentActionResBody
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.pause_torrent(
                info_hashes=["2b66980093bc11806fab50cb3cb41835b95a0362"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_torrent(
            info_hashes=info_hashes, schema=schema, request_options=request_options
        )
        return _response.data

    async def remove_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TorrentActionResBody:
        """
        Parameters
        ----------
        info_hashes : typing.Sequence[str]
            Hashes of torrents

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentActionResBody
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.remove_torrent(
                info_hashes=["2b66980093bc11806fab50cb3cb41835b95a0362"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_torrent(
            info_hashes=info_hashes, schema=schema, request_options=request_options
        )
        return _response.data

    async def resume_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TorrentActionResBody:
        """
        Parameters
        ----------
        info_hashes : typing.Sequence[str]
            Hashes of torrents

        schema : typing.Optional[str]
            A URL to the JSON Schema for this object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentActionResBody
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.resume_torrent(
                info_hashes=["2b66980093bc11806fab50cb3cb41835b95a0362"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_torrent(
            info_hashes=info_hashes, schema=schema, request_options=request_options
        )
        return _response.data

    async def get_torrents_total_speed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TorrentsTotalSpeedData:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TorrentsTotalSpeedData
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_torrents_total_speed()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_torrents_total_speed(request_options=request_options)
        return _response.data

    async def get_torrent(self, infohash: str, *, request_options: typing.Optional[RequestOptions] = None) -> Torrent:
        """
        Parameters
        ----------
        infohash : str
            Infohash of the torrent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Torrent
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_torrent(
                infohash="2b66980093bc11806fab50cb3cb41835b95a0362",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_torrent(infohash, request_options=request_options)
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
