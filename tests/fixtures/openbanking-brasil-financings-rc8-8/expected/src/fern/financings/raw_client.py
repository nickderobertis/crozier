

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
from ..errors.method_not_allowed_error import MethodNotAllowedError
from ..errors.not_acceptable_error import NotAcceptableError
from ..errors.not_found_error import NotFoundError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.response_error import ResponseError
from ..types.response_financings_contract import ResponseFinancingsContract
from ..types.response_financings_contract_list import ResponseFinancingsContractList
from ..types.response_financings_instalments import ResponseFinancingsInstalments
from ..types.response_financings_payments import ResponseFinancingsPayments
from ..types.response_financings_warranties import ResponseFinancingsWarranties
from pydantic import ValidationError


class RawFinancingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_contracts(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseFinancingsContractList]:
        """
        Método para obter a lista de contratos de empréstimo mantidos pelo cliente na instituição transmissora e para os quais ele tenha fornecido consentimento

        Parameters
        ----------
        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseFinancingsContractList]
            Lista de contratos obtida com sucesso.
        """
        _response = self._client_wrapper.httpx_client.request(
            "contracts",
            method="GET",
            params={
                "page": page,
                "page-size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseFinancingsContractList,
                    parse_obj_as(
                        type_=ResponseFinancingsContractList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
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

    def get_contracts_contract_id(
        self, contract_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResponseFinancingsContract]:
        """
        Método para obter os dados do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseFinancingsContract]
            Dados do contrato de financiamento identificado por contractId
        """
        _response = self._client_wrapper.httpx_client.request(
            f"contracts/{encode_path_param(contract_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseFinancingsContract,
                    parse_obj_as(
                        type_=ResponseFinancingsContract,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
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

    def get_contracts_contract_id_warranties(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseFinancingsWarranties]:
        """
        Método para obter a lista de garantias vinculadas ao contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseFinancingsWarranties]
            Lista de garantias vinculadas ao contrato de financiamento identificado por contractId
        """
        _response = self._client_wrapper.httpx_client.request(
            f"contracts/{encode_path_param(contract_id)}/warranties",
            method="GET",
            params={
                "page": page,
                "page-size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseFinancingsWarranties,
                    parse_obj_as(
                        type_=ResponseFinancingsWarranties,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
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

    def get_contracts_contract_id_scheduled_instalments(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseFinancingsInstalments]:
        """
        Método para obter os dados do cronograma de parcelas do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseFinancingsInstalments]
            Dados do cronograma de parcelas do contrato de financiamento identificado por contractId
        """
        _response = self._client_wrapper.httpx_client.request(
            f"contracts/{encode_path_param(contract_id)}/scheduled-instalments",
            method="GET",
            params={
                "page": page,
                "page-size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseFinancingsInstalments,
                    parse_obj_as(
                        type_=ResponseFinancingsInstalments,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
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

    def get_contracts_contract_id_payments(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResponseFinancingsPayments]:
        """
        Método para obter os dados de pagamentos do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResponseFinancingsPayments]
            Dados de pagamentos do contrato de financiamento identificado por contractId
        """
        _response = self._client_wrapper.httpx_client.request(
            f"contracts/{encode_path_param(contract_id)}/payments",
            method="GET",
            params={
                "page": page,
                "page-size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseFinancingsPayments,
                    parse_obj_as(
                        type_=ResponseFinancingsPayments,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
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


class AsyncRawFinancingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_contracts(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseFinancingsContractList]:
        """
        Método para obter a lista de contratos de empréstimo mantidos pelo cliente na instituição transmissora e para os quais ele tenha fornecido consentimento

        Parameters
        ----------
        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseFinancingsContractList]
            Lista de contratos obtida com sucesso.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "contracts",
            method="GET",
            params={
                "page": page,
                "page-size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseFinancingsContractList,
                    parse_obj_as(
                        type_=ResponseFinancingsContractList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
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

    async def get_contracts_contract_id(
        self, contract_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResponseFinancingsContract]:
        """
        Método para obter os dados do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseFinancingsContract]
            Dados do contrato de financiamento identificado por contractId
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"contracts/{encode_path_param(contract_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseFinancingsContract,
                    parse_obj_as(
                        type_=ResponseFinancingsContract,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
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

    async def get_contracts_contract_id_warranties(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseFinancingsWarranties]:
        """
        Método para obter a lista de garantias vinculadas ao contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseFinancingsWarranties]
            Lista de garantias vinculadas ao contrato de financiamento identificado por contractId
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"contracts/{encode_path_param(contract_id)}/warranties",
            method="GET",
            params={
                "page": page,
                "page-size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseFinancingsWarranties,
                    parse_obj_as(
                        type_=ResponseFinancingsWarranties,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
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

    async def get_contracts_contract_id_scheduled_instalments(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseFinancingsInstalments]:
        """
        Método para obter os dados do cronograma de parcelas do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseFinancingsInstalments]
            Dados do cronograma de parcelas do contrato de financiamento identificado por contractId
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"contracts/{encode_path_param(contract_id)}/scheduled-instalments",
            method="GET",
            params={
                "page": page,
                "page-size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseFinancingsInstalments,
                    parse_obj_as(
                        type_=ResponseFinancingsInstalments,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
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

    async def get_contracts_contract_id_payments(
        self,
        contract_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResponseFinancingsPayments]:
        """
        Método para obter os dados de pagamentos do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora

        Parameters
        ----------
        contract_id : str
            Identificador do contrato para todos os tipos de operação de crédito.

        page : typing.Optional[int]
            Número da página que está sendo requisitada (o valor da primeira página é 1).

        page_size : typing.Optional[int]
            Quantidade total de registros por páginas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResponseFinancingsPayments]
            Dados de pagamentos do contrato de financiamento identificado por contractId
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"contracts/{encode_path_param(contract_id)}/payments",
            method="GET",
            params={
                "page": page,
                "page-size": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResponseFinancingsPayments,
                    parse_obj_as(
                        type_=ResponseFinancingsPayments,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 405:
                raise MethodNotAllowedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 406:
                raise NotAcceptableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ResponseError,
                        parse_obj_as(
                            type_=ResponseError,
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
