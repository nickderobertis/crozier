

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
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.inbound_enrollment import InboundEnrollment
from ..types.object_created_response import ObjectCreatedResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDfspClientCertificateClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_dfsp_inbound_enrollments(
        self,
        dfsp_id: str,
        *,
        state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[InboundEnrollment]]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        state : typing.Optional[str]
            state to filter enrollments by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[InboundEnrollment]]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/enrollments/inbound",
            method="GET",
            params={
                "state": state,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[InboundEnrollment],
                    parse_obj_as(
                        type_=typing.List[InboundEnrollment],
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

    def create_dfsp_inbound_enrollment(
        self, dfsp_id: str, *, client_csr: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ObjectCreatedResponse]:
        """
        Create an InboundEnrollment, associate the CSR to it, and set its state to CSR_LOADED. It validates that the CSR Public Key length is at least 4096 bits and that the CSR signature algorithm is 'sha256WithRSAEncryption'

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        client_csr : str
            PEM encoded CSR

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ObjectCreatedResponse]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/enrollments/inbound",
            method="POST",
            json={
                "clientCSR": client_csr,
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
                    ObjectCreatedResponse,
                    parse_obj_as(
                        type_=ObjectCreatedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_dfsp_inbound_enrollment(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InboundEnrollment]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        en_id : str
            Enrollment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InboundEnrollment]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/enrollments/inbound/{encode_path_param(en_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InboundEnrollment,
                    parse_obj_as(
                        type_=InboundEnrollment,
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

    def sign_dfsp_inbound_enrollment(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InboundEnrollment]:
        """
        The Connection Manager creates a Certificate based on the CSR, using the internal CA. It adds this certificate to the enrollment and updates its state to CERT_SIGNED

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        en_id : str
            Enrollment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InboundEnrollment]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/enrollments/inbound/{encode_path_param(en_id)}/sign",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InboundEnrollment,
                    parse_obj_as(
                        type_=InboundEnrollment,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawDfspClientCertificateClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_dfsp_inbound_enrollments(
        self,
        dfsp_id: str,
        *,
        state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[InboundEnrollment]]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        state : typing.Optional[str]
            state to filter enrollments by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[InboundEnrollment]]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/enrollments/inbound",
            method="GET",
            params={
                "state": state,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[InboundEnrollment],
                    parse_obj_as(
                        type_=typing.List[InboundEnrollment],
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

    async def create_dfsp_inbound_enrollment(
        self, dfsp_id: str, *, client_csr: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ObjectCreatedResponse]:
        """
        Create an InboundEnrollment, associate the CSR to it, and set its state to CSR_LOADED. It validates that the CSR Public Key length is at least 4096 bits and that the CSR signature algorithm is 'sha256WithRSAEncryption'

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        client_csr : str
            PEM encoded CSR

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ObjectCreatedResponse]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/enrollments/inbound",
            method="POST",
            json={
                "clientCSR": client_csr,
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
                    ObjectCreatedResponse,
                    parse_obj_as(
                        type_=ObjectCreatedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_dfsp_inbound_enrollment(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InboundEnrollment]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        en_id : str
            Enrollment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InboundEnrollment]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/enrollments/inbound/{encode_path_param(en_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InboundEnrollment,
                    parse_obj_as(
                        type_=InboundEnrollment,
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

    async def sign_dfsp_inbound_enrollment(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InboundEnrollment]:
        """
        The Connection Manager creates a Certificate based on the CSR, using the internal CA. It adds this certificate to the enrollment and updates its state to CERT_SIGNED

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        en_id : str
            Enrollment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InboundEnrollment]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/enrollments/inbound/{encode_path_param(en_id)}/sign",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InboundEnrollment,
                    parse_obj_as(
                        type_=InboundEnrollment,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
