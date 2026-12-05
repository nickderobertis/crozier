

import json
import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.jsonable_encoder import encode_path_param, jsonable_encoder
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_downloads(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Download]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Download]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "download",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Download],
                    parse_obj_as(
                        type_=typing.List[Download],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[Download]:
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
        HttpResponse[Download]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "download",
            method="POST",
            json={
                "addTopOfQueue": add_top_of_queue,
                "category": category,
                "contentLayout": content_layout,
                "incompleteSavePath": incomplete_save_path,
                "isIncompleteSavePathEnabled": is_incomplete_save_path_enabled,
                "name": name,
                "overwrite": overwrite,
                "savePath": save_path,
                "startDownload": start_download,
                "tags": tags,
                "url": url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Download,
                    parse_obj_as(
                        type_=Download,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_download_with_files(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DownloadActionResBody]:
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
        HttpResponse[DownloadActionResBody]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "download/delete",
            method="POST",
            json={
                "$schema": schema,
                "ids": ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadActionResBody,
                    parse_obj_as(
                        type_=DownloadActionResBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_download_meta(
        self, *, url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DownloadMeta]:
        """
        Parameters
        ----------
        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DownloadMeta]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "download/meta",
            method="POST",
            json={
                "url": url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadMeta,
                    parse_obj_as(
                        type_=DownloadMeta,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_new_file_name_for_path(
        self, *, file_name: str, save_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        file_name : str

        save_path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "download/new-file-name",
            method="POST",
            json={
                "fileName": file_name,
                "savePath": save_path,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def pause_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DownloadActionResBody]:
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
        HttpResponse[DownloadActionResBody]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "download/pause",
            method="POST",
            json={
                "$schema": schema,
                "ids": ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadActionResBody,
                    parse_obj_as(
                        type_=DownloadActionResBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def remove_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DownloadActionResBody]:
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
        HttpResponse[DownloadActionResBody]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "download/remove",
            method="POST",
            json={
                "$schema": schema,
                "ids": ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadActionResBody,
                    parse_obj_as(
                        type_=DownloadActionResBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def resume_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DownloadActionResBody]:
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
        HttpResponse[DownloadActionResBody]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "download/resume",
            method="POST",
            json={
                "$schema": schema,
                "ids": ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadActionResBody,
                    parse_obj_as(
                        type_=DownloadActionResBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_downloads_total_speed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DownloadsTotalSpeedData]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DownloadsTotalSpeedData]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "download/speed",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadsTotalSpeedData,
                    parse_obj_as(
                        type_=DownloadsTotalSpeedData,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_download(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Download]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Download]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"download/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Download,
                    parse_obj_as(
                        type_=Download,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_torrent_meta_info_with_file(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TorrentMeta]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TorrentMeta]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "meta/file",
            method="POST",
            data={},
            files={},
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentMeta,
                    parse_obj_as(
                        type_=TorrentMeta,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_torrent_meta_info_with_magnet(
        self, *, magnet: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TorrentMeta]:
        """
        Parameters
        ----------
        magnet : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TorrentMeta]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "meta/magnet",
            method="POST",
            json={
                "magnet": magnet,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentMeta,
                    parse_obj_as(
                        type_=TorrentMeta,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_file_system_nodes(
        self, *, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetFileSystemNodesResBody]:
        """
        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetFileSystemNodesResBody]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "os/filesystem",
            method="POST",
            json={
                "path": path,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFileSystemNodesResBody,
                    parse_obj_as(
                        type_=GetFileSystemNodesResBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def add_save_path(
        self, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[bool]:
        """
        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "settings/add-save-path",
            method="POST",
            json=request,
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_save_paths(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "settings/save-paths",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_all_torrents(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetTorrentsResBody]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetTorrentsResBody]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "torrent",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetTorrentsResBody,
                    parse_obj_as(
                        type_=GetTorrentsResBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[Torrent]:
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
        HttpResponse[Torrent]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "torrent",
            method="POST",
            data={
                "$schema": schema,
                "addTopOfQueue": add_top_of_queue,
                "category": category,
                "contentLayout": content_layout,
                "downloadSequentially": download_sequentially,
                "files": json.dumps(jsonable_encoder(files)),
                "incompleteSavePath": incomplete_save_path,
                "isIncompleteSavePathEnabled": is_incomplete_save_path_enabled,
                "magnet": magnet,
                "savePath": save_path,
                "skipHashCheck": skip_hash_check,
                "startTorrent": start_torrent,
                "tags": jsonable_encoder(tags) if tags is not OMIT else OMIT,
            },
            files={
                **(
                    {"torrentFile": (None, json.dumps(jsonable_encoder(torrent_file)), "application/x-bittorrent")}
                    if torrent_file is not OMIT
                    else {}
                ),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Torrent,
                    parse_obj_as(
                        type_=Torrent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TorrentActionResBody]:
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
        HttpResponse[TorrentActionResBody]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "torrent/delete",
            method="POST",
            json={
                "$schema": schema,
                "infoHashes": info_hashes,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentActionResBody,
                    parse_obj_as(
                        type_=TorrentActionResBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def pause_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TorrentActionResBody]:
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
        HttpResponse[TorrentActionResBody]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "torrent/pause",
            method="POST",
            json={
                "$schema": schema,
                "infoHashes": info_hashes,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentActionResBody,
                    parse_obj_as(
                        type_=TorrentActionResBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def remove_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TorrentActionResBody]:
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
        HttpResponse[TorrentActionResBody]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "torrent/remove",
            method="POST",
            json={
                "$schema": schema,
                "infoHashes": info_hashes,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentActionResBody,
                    parse_obj_as(
                        type_=TorrentActionResBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def resume_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TorrentActionResBody]:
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
        HttpResponse[TorrentActionResBody]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "torrent/resume",
            method="POST",
            json={
                "$schema": schema,
                "infoHashes": info_hashes,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentActionResBody,
                    parse_obj_as(
                        type_=TorrentActionResBody,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_torrents_total_speed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TorrentsTotalSpeedData]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TorrentsTotalSpeedData]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "torrent/speed",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentsTotalSpeedData,
                    parse_obj_as(
                        type_=TorrentsTotalSpeedData,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_torrent(
        self, infohash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Torrent]:
        """
        Parameters
        ----------
        infohash : str
            Infohash of the torrent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Torrent]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"torrent/{encode_path_param(infohash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Torrent,
                    parse_obj_as(
                        type_=Torrent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_downloads(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Download]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Download]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "download",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Download],
                    parse_obj_as(
                        type_=typing.List[Download],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[Download]:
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
        AsyncHttpResponse[Download]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "download",
            method="POST",
            json={
                "addTopOfQueue": add_top_of_queue,
                "category": category,
                "contentLayout": content_layout,
                "incompleteSavePath": incomplete_save_path,
                "isIncompleteSavePathEnabled": is_incomplete_save_path_enabled,
                "name": name,
                "overwrite": overwrite,
                "savePath": save_path,
                "startDownload": start_download,
                "tags": tags,
                "url": url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Download,
                    parse_obj_as(
                        type_=Download,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_download_with_files(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DownloadActionResBody]:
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
        AsyncHttpResponse[DownloadActionResBody]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "download/delete",
            method="POST",
            json={
                "$schema": schema,
                "ids": ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadActionResBody,
                    parse_obj_as(
                        type_=DownloadActionResBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_download_meta(
        self, *, url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DownloadMeta]:
        """
        Parameters
        ----------
        url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DownloadMeta]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "download/meta",
            method="POST",
            json={
                "url": url,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadMeta,
                    parse_obj_as(
                        type_=DownloadMeta,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_new_file_name_for_path(
        self, *, file_name: str, save_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        file_name : str

        save_path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "download/new-file-name",
            method="POST",
            json={
                "fileName": file_name,
                "savePath": save_path,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def pause_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DownloadActionResBody]:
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
        AsyncHttpResponse[DownloadActionResBody]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "download/pause",
            method="POST",
            json={
                "$schema": schema,
                "ids": ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadActionResBody,
                    parse_obj_as(
                        type_=DownloadActionResBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def remove_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DownloadActionResBody]:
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
        AsyncHttpResponse[DownloadActionResBody]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "download/remove",
            method="POST",
            json={
                "$schema": schema,
                "ids": ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadActionResBody,
                    parse_obj_as(
                        type_=DownloadActionResBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def resume_download(
        self,
        *,
        ids: typing.Sequence[int],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DownloadActionResBody]:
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
        AsyncHttpResponse[DownloadActionResBody]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "download/resume",
            method="POST",
            json={
                "$schema": schema,
                "ids": ids,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadActionResBody,
                    parse_obj_as(
                        type_=DownloadActionResBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_downloads_total_speed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DownloadsTotalSpeedData]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DownloadsTotalSpeedData]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "download/speed",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadsTotalSpeedData,
                    parse_obj_as(
                        type_=DownloadsTotalSpeedData,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_download(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Download]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Download]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"download/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Download,
                    parse_obj_as(
                        type_=Download,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_torrent_meta_info_with_file(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TorrentMeta]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TorrentMeta]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "meta/file",
            method="POST",
            data={},
            files={},
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentMeta,
                    parse_obj_as(
                        type_=TorrentMeta,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_torrent_meta_info_with_magnet(
        self, *, magnet: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TorrentMeta]:
        """
        Parameters
        ----------
        magnet : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TorrentMeta]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "meta/magnet",
            method="POST",
            json={
                "magnet": magnet,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentMeta,
                    parse_obj_as(
                        type_=TorrentMeta,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_file_system_nodes(
        self, *, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetFileSystemNodesResBody]:
        """
        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetFileSystemNodesResBody]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "os/filesystem",
            method="POST",
            json={
                "path": path,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFileSystemNodesResBody,
                    parse_obj_as(
                        type_=GetFileSystemNodesResBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def add_save_path(
        self, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[bool]:
        """
        Parameters
        ----------
        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "settings/add-save-path",
            method="POST",
            json=request,
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_save_paths(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "settings/save-paths",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_all_torrents(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetTorrentsResBody]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetTorrentsResBody]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "torrent",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetTorrentsResBody,
                    parse_obj_as(
                        type_=GetTorrentsResBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[Torrent]:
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
        AsyncHttpResponse[Torrent]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "torrent",
            method="POST",
            data={
                "$schema": schema,
                "addTopOfQueue": add_top_of_queue,
                "category": category,
                "contentLayout": content_layout,
                "downloadSequentially": download_sequentially,
                "files": json.dumps(jsonable_encoder(files)),
                "incompleteSavePath": incomplete_save_path,
                "isIncompleteSavePathEnabled": is_incomplete_save_path_enabled,
                "magnet": magnet,
                "savePath": save_path,
                "skipHashCheck": skip_hash_check,
                "startTorrent": start_torrent,
                "tags": jsonable_encoder(tags) if tags is not OMIT else OMIT,
            },
            files={
                **(
                    {"torrentFile": (None, json.dumps(jsonable_encoder(torrent_file)), "application/x-bittorrent")}
                    if torrent_file is not OMIT
                    else {}
                ),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Torrent,
                    parse_obj_as(
                        type_=Torrent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TorrentActionResBody]:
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
        AsyncHttpResponse[TorrentActionResBody]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "torrent/delete",
            method="POST",
            json={
                "$schema": schema,
                "infoHashes": info_hashes,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentActionResBody,
                    parse_obj_as(
                        type_=TorrentActionResBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def pause_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TorrentActionResBody]:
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
        AsyncHttpResponse[TorrentActionResBody]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "torrent/pause",
            method="POST",
            json={
                "$schema": schema,
                "infoHashes": info_hashes,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentActionResBody,
                    parse_obj_as(
                        type_=TorrentActionResBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def remove_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TorrentActionResBody]:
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
        AsyncHttpResponse[TorrentActionResBody]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "torrent/remove",
            method="POST",
            json={
                "$schema": schema,
                "infoHashes": info_hashes,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentActionResBody,
                    parse_obj_as(
                        type_=TorrentActionResBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def resume_torrent(
        self,
        *,
        info_hashes: typing.Sequence[str],
        schema: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TorrentActionResBody]:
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
        AsyncHttpResponse[TorrentActionResBody]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "torrent/resume",
            method="POST",
            json={
                "$schema": schema,
                "infoHashes": info_hashes,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentActionResBody,
                    parse_obj_as(
                        type_=TorrentActionResBody,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_torrents_total_speed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TorrentsTotalSpeedData]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TorrentsTotalSpeedData]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "torrent/speed",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TorrentsTotalSpeedData,
                    parse_obj_as(
                        type_=TorrentsTotalSpeedData,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_torrent(
        self, infohash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Torrent]:
        """
        Parameters
        ----------
        infohash : str
            Infohash of the torrent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Torrent]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"torrent/{encode_path_param(infohash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Torrent,
                    parse_obj_as(
                        type_=Torrent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
