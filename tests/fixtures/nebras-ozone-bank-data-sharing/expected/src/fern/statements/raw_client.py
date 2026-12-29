

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error400 import Error400
from ..types.error403 import Error403
from ..types.error500 import Error500
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from .types.get_statements_by_account_id_response import GetStatementsByAccountIdResponse
from pydantic import ValidationError


class RawStatementsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_statements_by_account_id(
        self,
        account_id: str,
        *,
        page: int,
        page_size: int,
        from_statement_date: typing.Optional[dt.date] = None,
        to_statement_date: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetStatementsByAccountIdResponse]:
        """
        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        from_statement_date : typing.Optional[dt.date]
            Start date for filtering of the Statements on the OpeningDate field. If this is not populated, the start date will be open ended

        to_statement_date : typing.Optional[dt.date]
            End date for filtering of the Statements on the OpeningDate.  If this is not populated, the end date will be open ended

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetStatementsByAccountIdResponse]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"accounts/{encode_path_param(account_id)}/statements",
            method="GET",
            params={
                "page": page,
                "page-size": page_size,
                "fromStatementDate": str(from_statement_date) if from_statement_date is not None else None,
                "toStatementDate": str(to_statement_date) if to_statement_date is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetStatementsByAccountIdResponse,
                    parse_obj_as(
                        type_=GetStatementsByAccountIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error400,
                        parse_obj_as(
                            type_=Error400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error403,
                        parse_obj_as(
                            type_=Error403,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error500,
                        parse_obj_as(
                            type_=Error500,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawStatementsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_statements_by_account_id(
        self,
        account_id: str,
        *,
        page: int,
        page_size: int,
        from_statement_date: typing.Optional[dt.date] = None,
        to_statement_date: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetStatementsByAccountIdResponse]:
        """
        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        from_statement_date : typing.Optional[dt.date]
            Start date for filtering of the Statements on the OpeningDate field. If this is not populated, the start date will be open ended

        to_statement_date : typing.Optional[dt.date]
            End date for filtering of the Statements on the OpeningDate.  If this is not populated, the end date will be open ended

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetStatementsByAccountIdResponse]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"accounts/{encode_path_param(account_id)}/statements",
            method="GET",
            params={
                "page": page,
                "page-size": page_size,
                "fromStatementDate": str(from_statement_date) if from_statement_date is not None else None,
                "toStatementDate": str(to_statement_date) if to_statement_date is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetStatementsByAccountIdResponse,
                    parse_obj_as(
                        type_=GetStatementsByAccountIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error400,
                        parse_obj_as(
                            type_=Error400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error403,
                        parse_obj_as(
                            type_=Error403,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error500,
                        parse_obj_as(
                            type_=Error500,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
