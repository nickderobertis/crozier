

import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.jsonable_encoder import encode_path_param
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def query_an_account_or_message(
        self,
        id: Url,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetQueryIdResponse]:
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
        HttpResponse[GetQueryIdResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}",
            method="GET",
            params={
                "include_receipt": include_receipt,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdResponse,
                    parse_obj_as(
                        type_=GetQueryIdResponse,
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

    def query_an_account_or_messages_chains(
        self, id: Url, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetQueryIdChainResponse]:
        """
        Parameters
        ----------
        id : Url
            The ID of the account or message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetQueryIdChainResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/chain",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdChainResponse,
                    parse_obj_as(
                        type_=GetQueryIdChainResponse,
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
    ) -> HttpResponse[GetQueryIdChainNameResponse]:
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
        HttpResponse[GetQueryIdChainNameResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/chain/{encode_path_param(name)}",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "expand": expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdChainNameResponse,
                    parse_obj_as(
                        type_=GetQueryIdChainNameResponse,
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

    def query_a_chain_entry_by_index(
        self,
        id: Url,
        name: str,
        index: float,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ChainEntryRecord]:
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
        HttpResponse[ChainEntryRecord]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/chain/{encode_path_param(name)}/index/{encode_path_param(index)}",
            method="GET",
            params={
                "include_receipt": include_receipt,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChainEntryRecord,
                    parse_obj_as(
                        type_=ChainEntryRecord,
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

    def look_up_a_chain_entry_by_value(
        self,
        id: Url,
        name: str,
        value: Bytes,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ChainEntryRecord]:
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
        HttpResponse[ChainEntryRecord]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/chain/{encode_path_param(name)}/entry/{encode_path_param(value)}",
            method="GET",
            params={
                "include_receipt": include_receipt,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChainEntryRecord,
                    parse_obj_as(
                        type_=ChainEntryRecord,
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

    def query_a_data_account(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetQueryIdDataResponse]:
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
        HttpResponse[GetQueryIdDataResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/data",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "expand": expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdDataResponse,
                    parse_obj_as(
                        type_=GetQueryIdDataResponse,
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

    def query_a_data_entry_by_index(
        self, id: Url, index: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetQueryIdDataIndexIndexResponse]:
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
        HttpResponse[GetQueryIdDataIndexIndexResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/data/index/{encode_path_param(index)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdDataIndexIndexResponse,
                    parse_obj_as(
                        type_=GetQueryIdDataIndexIndexResponse,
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

    def look_up_a_data_entry_by_hash(
        self, id: Url, hash: Hash, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetQueryIdDataEntryHashResponse]:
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
        HttpResponse[GetQueryIdDataEntryHashResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/data/entry/{encode_path_param(hash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdDataEntryHashResponse,
                    parse_obj_as(
                        type_=GetQueryIdDataEntryHashResponse,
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

    def query_an_identitys_directory_entries(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetQueryIdDirectoryResponse]:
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
        HttpResponse[GetQueryIdDirectoryResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/directory",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "expand": expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdDirectoryResponse,
                    parse_obj_as(
                        type_=GetQueryIdDirectoryResponse,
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

    def query_an_accounts_pending_transactions(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetQueryIdPendingResponse]:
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
        HttpResponse[GetQueryIdPendingResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/pending",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "expand": expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdPendingResponse,
                    parse_obj_as(
                        type_=GetQueryIdPendingResponse,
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

    def list_minor_blocks(
        self,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "block/minor",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "omit_empty": omit_empty,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_major_blocks(
        self,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "block/major",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "omit_empty": omit_empty,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def query_a_minor_block(
        self,
        index: float,
        *,
        entry_start: typing.Optional[float] = None,
        entry_count: typing.Optional[float] = None,
        entry_from_end: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"block/minor/{encode_path_param(index)}",
            method="GET",
            params={
                "entry_start": entry_start,
                "entry_count": entry_count,
                "entry_from_end": entry_from_end,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def query_a_major_block(
        self,
        index: float,
        *,
        minor_start: typing.Optional[float] = None,
        minor_count: typing.Optional[float] = None,
        minor_from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"block/major/{encode_path_param(index)}",
            method="GET",
            params={
                "minor_start": minor_start,
                "minor_count": minor_count,
                "minor_from_end": minor_from_end,
                "omit_empty": omit_empty,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def search_an_account_for_an_anchor(
        self,
        id: Url,
        value: Hash,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"search/{encode_path_param(id)}/anchor/{encode_path_param(value)}",
            method="GET",
            params={
                "include_receipt": include_receipt,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def search_an_account_for_a_public_key(
        self,
        id: Url,
        value: GetSearchIdPublicKeyValueRequestValue,
        *,
        type: typing.Optional[SignatureType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"search/{encode_path_param(id)}/publicKey/{encode_path_param(value)}",
            method="GET",
            params={
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def search_an_account_for_a_delegate(
        self, id: Url, value: Url, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"search/{encode_path_param(id)}/delegate/{encode_path_param(value)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def submit_a_transaction(
        self,
        *,
        verify: typing.Optional[bool] = None,
        wait: typing.Optional[bool] = None,
        signatures: typing.Optional[typing.Sequence[Signature]] = OMIT,
        transaction: typing.Optional[typing.Sequence[Transaction]] = OMIT,
        messages: typing.Optional[typing.Sequence[Message]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "submit",
            method="POST",
            params={
                "verify": verify,
                "wait": wait,
            },
            json={
                "signatures": signatures,
                "transaction": transaction,
                "messages": messages,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def api_v3query(
        self,
        *,
        jsonrpc: typing.Optional[PostV3RequestJsonrpc] = OMIT,
        method: typing.Optional[PostV3RequestMethod] = OMIT,
        id: typing.Optional[int] = OMIT,
        params: typing.Optional[PostV3RequestParams] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostV3Response]:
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
        HttpResponse[PostV3Response]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v3",
            method="POST",
            json={
                "jsonrpc": jsonrpc,
                "method": method,
                "id": id,
                "params": convert_and_respect_annotation_metadata(
                    object_=params, annotation=PostV3RequestParams, direction="write"
                ),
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
                    PostV3Response,
                    parse_obj_as(
                        type_=PostV3Response,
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

    async def query_an_account_or_message(
        self,
        id: Url,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetQueryIdResponse]:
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
        AsyncHttpResponse[GetQueryIdResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}",
            method="GET",
            params={
                "include_receipt": include_receipt,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdResponse,
                    parse_obj_as(
                        type_=GetQueryIdResponse,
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

    async def query_an_account_or_messages_chains(
        self, id: Url, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetQueryIdChainResponse]:
        """
        Parameters
        ----------
        id : Url
            The ID of the account or message

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetQueryIdChainResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/chain",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdChainResponse,
                    parse_obj_as(
                        type_=GetQueryIdChainResponse,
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
    ) -> AsyncHttpResponse[GetQueryIdChainNameResponse]:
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
        AsyncHttpResponse[GetQueryIdChainNameResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/chain/{encode_path_param(name)}",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "expand": expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdChainNameResponse,
                    parse_obj_as(
                        type_=GetQueryIdChainNameResponse,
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

    async def query_a_chain_entry_by_index(
        self,
        id: Url,
        name: str,
        index: float,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ChainEntryRecord]:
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
        AsyncHttpResponse[ChainEntryRecord]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/chain/{encode_path_param(name)}/index/{encode_path_param(index)}",
            method="GET",
            params={
                "include_receipt": include_receipt,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChainEntryRecord,
                    parse_obj_as(
                        type_=ChainEntryRecord,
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

    async def look_up_a_chain_entry_by_value(
        self,
        id: Url,
        name: str,
        value: Bytes,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ChainEntryRecord]:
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
        AsyncHttpResponse[ChainEntryRecord]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/chain/{encode_path_param(name)}/entry/{encode_path_param(value)}",
            method="GET",
            params={
                "include_receipt": include_receipt,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ChainEntryRecord,
                    parse_obj_as(
                        type_=ChainEntryRecord,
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

    async def query_a_data_account(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetQueryIdDataResponse]:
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
        AsyncHttpResponse[GetQueryIdDataResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/data",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "expand": expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdDataResponse,
                    parse_obj_as(
                        type_=GetQueryIdDataResponse,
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

    async def query_a_data_entry_by_index(
        self, id: Url, index: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetQueryIdDataIndexIndexResponse]:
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
        AsyncHttpResponse[GetQueryIdDataIndexIndexResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/data/index/{encode_path_param(index)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdDataIndexIndexResponse,
                    parse_obj_as(
                        type_=GetQueryIdDataIndexIndexResponse,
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

    async def look_up_a_data_entry_by_hash(
        self, id: Url, hash: Hash, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetQueryIdDataEntryHashResponse]:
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
        AsyncHttpResponse[GetQueryIdDataEntryHashResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/data/entry/{encode_path_param(hash)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdDataEntryHashResponse,
                    parse_obj_as(
                        type_=GetQueryIdDataEntryHashResponse,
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

    async def query_an_identitys_directory_entries(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetQueryIdDirectoryResponse]:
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
        AsyncHttpResponse[GetQueryIdDirectoryResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/directory",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "expand": expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdDirectoryResponse,
                    parse_obj_as(
                        type_=GetQueryIdDirectoryResponse,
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

    async def query_an_accounts_pending_transactions(
        self,
        id: Url,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        expand: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetQueryIdPendingResponse]:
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
        AsyncHttpResponse[GetQueryIdPendingResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"query/{encode_path_param(id)}/pending",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "expand": expand,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetQueryIdPendingResponse,
                    parse_obj_as(
                        type_=GetQueryIdPendingResponse,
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

    async def list_minor_blocks(
        self,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "block/minor",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "omit_empty": omit_empty,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_major_blocks(
        self,
        *,
        start: typing.Optional[float] = None,
        count: typing.Optional[float] = None,
        from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "block/major",
            method="GET",
            params={
                "start": start,
                "count": count,
                "from_end": from_end,
                "omit_empty": omit_empty,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def query_a_minor_block(
        self,
        index: float,
        *,
        entry_start: typing.Optional[float] = None,
        entry_count: typing.Optional[float] = None,
        entry_from_end: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"block/minor/{encode_path_param(index)}",
            method="GET",
            params={
                "entry_start": entry_start,
                "entry_count": entry_count,
                "entry_from_end": entry_from_end,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def query_a_major_block(
        self,
        index: float,
        *,
        minor_start: typing.Optional[float] = None,
        minor_count: typing.Optional[float] = None,
        minor_from_end: typing.Optional[bool] = None,
        omit_empty: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"block/major/{encode_path_param(index)}",
            method="GET",
            params={
                "minor_start": minor_start,
                "minor_count": minor_count,
                "minor_from_end": minor_from_end,
                "omit_empty": omit_empty,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def search_an_account_for_an_anchor(
        self,
        id: Url,
        value: Hash,
        *,
        include_receipt: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"search/{encode_path_param(id)}/anchor/{encode_path_param(value)}",
            method="GET",
            params={
                "include_receipt": include_receipt,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def search_an_account_for_a_public_key(
        self,
        id: Url,
        value: GetSearchIdPublicKeyValueRequestValue,
        *,
        type: typing.Optional[SignatureType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"search/{encode_path_param(id)}/publicKey/{encode_path_param(value)}",
            method="GET",
            params={
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def search_an_account_for_a_delegate(
        self, id: Url, value: Url, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"search/{encode_path_param(id)}/delegate/{encode_path_param(value)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def submit_a_transaction(
        self,
        *,
        verify: typing.Optional[bool] = None,
        wait: typing.Optional[bool] = None,
        signatures: typing.Optional[typing.Sequence[Signature]] = OMIT,
        transaction: typing.Optional[typing.Sequence[Transaction]] = OMIT,
        messages: typing.Optional[typing.Sequence[Message]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "submit",
            method="POST",
            params={
                "verify": verify,
                "wait": wait,
            },
            json={
                "signatures": signatures,
                "transaction": transaction,
                "messages": messages,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def api_v3query(
        self,
        *,
        jsonrpc: typing.Optional[PostV3RequestJsonrpc] = OMIT,
        method: typing.Optional[PostV3RequestMethod] = OMIT,
        id: typing.Optional[int] = OMIT,
        params: typing.Optional[PostV3RequestParams] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostV3Response]:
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
        AsyncHttpResponse[PostV3Response]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v3",
            method="POST",
            json={
                "jsonrpc": jsonrpc,
                "method": method,
                "id": id,
                "params": convert_and_respect_annotation_metadata(
                    object_=params, annotation=PostV3RequestParams, direction="write"
                ),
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
                    PostV3Response,
                    parse_obj_as(
                        type_=PostV3Response,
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
