

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.leaf_ref_options import LeafRefOptions
from pydantic import ValidationError


class RawList1ANameClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_list1a_name_values_leafref(
        self, target: str, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LeafRefOptions]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        list_id : str
            key {list-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LeafRefOptions]
            GET OK 200
        """
        _response = self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/list1a/{encode_path_param(list_id)}/name/values",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LeafRefOptions,
                    parse_obj_as(
                        type_=LeafRefOptions,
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


class AsyncRawList1ANameClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_list1a_name_values_leafref(
        self, target: str, list_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LeafRefOptions]:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        list_id : str
            key {list-id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LeafRefOptions]
            GET OK 200
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"testdevice/v1.0.x/{encode_path_param(target)}/list1a/{encode_path_param(list_id)}/name/values",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LeafRefOptions,
                    parse_obj_as(
                        type_=LeafRefOptions,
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
