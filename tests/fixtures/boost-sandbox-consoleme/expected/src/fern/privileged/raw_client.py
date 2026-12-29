

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.create_clone_request_response import CreateCloneRequestResponse
from .types.clone_role_request_model_options import CloneRoleRequestModelOptions
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPrivilegedClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def clone_a_role(
        self,
        *,
        account_id: str,
        role_name: str,
        dest_account_id: str,
        dest_role_name: str,
        options: CloneRoleRequestModelOptions,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateCloneRequestResponse]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        dest_account_id : str

        dest_role_name : str

        options : CloneRoleRequestModelOptions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateCloneRequestResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "clone/role",
            method="POST",
            json={
                "account_id": account_id,
                "role_name": role_name,
                "dest_account_id": dest_account_id,
                "dest_role_name": dest_role_name,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=CloneRoleRequestModelOptions, direction="write"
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
                    CreateCloneRequestResponse,
                    parse_obj_as(
                        type_=CreateCloneRequestResponse,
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


class AsyncRawPrivilegedClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def clone_a_role(
        self,
        *,
        account_id: str,
        role_name: str,
        dest_account_id: str,
        dest_role_name: str,
        options: CloneRoleRequestModelOptions,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateCloneRequestResponse]:
        """
        Parameters
        ----------
        account_id : str

        role_name : str

        dest_account_id : str

        dest_role_name : str

        options : CloneRoleRequestModelOptions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateCloneRequestResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "clone/role",
            method="POST",
            json={
                "account_id": account_id,
                "role_name": role_name,
                "dest_account_id": dest_account_id,
                "dest_role_name": dest_role_name,
                "options": convert_and_respect_annotation_metadata(
                    object_=options, annotation=CloneRoleRequestModelOptions, direction="write"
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
                    CreateCloneRequestResponse,
                    parse_obj_as(
                        type_=CreateCloneRequestResponse,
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
