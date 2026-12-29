

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.web_response import WebResponse
from pydantic import ValidationError


class RawManagedPoliciesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_details_about_managed_policies_attached_to_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[WebResponse]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WebResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"managed_policies_on_role/{encode_path_param(account_id)}/{encode_path_param(role_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WebResponse,
                    parse_obj_as(
                        type_=WebResponse,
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


class AsyncRawManagedPoliciesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_details_about_managed_policies_attached_to_a_role(
        self, account_id: str, role_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WebResponse]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WebResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"managed_policies_on_role/{encode_path_param(account_id)}/{encode_path_param(role_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WebResponse,
                    parse_obj_as(
                        type_=WebResponse,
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
