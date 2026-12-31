

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.not_found_error import NotFoundError
from ..types.base_server_cert_intermediate_chain import BaseServerCertIntermediateChain
from ..types.dfsp_server_cert import DfspServerCert
from ..types.server_cert import ServerCert
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDfspServerCertificatesConfigurationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_dfsp_server_certs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[DfspServerCert]]:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[DfspServerCert]]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            "dfsps/servercerts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DfspServerCert],
                    parse_obj_as(
                        type_=typing.List[DfspServerCert],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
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

    def get_dfsp_server_certs(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ServerCert]:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerCert]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/servercerts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerCert,
                    parse_obj_as(
                        type_=ServerCert,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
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

    def create_dfsp_server_certs(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[BaseServerCertIntermediateChain] = OMIT,
        server_certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ServerCert]:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded root CA certificate

        intermediate_chain : typing.Optional[BaseServerCertIntermediateChain]
            PEM-encoded intermediate chain certificates (string or array of strings)

        server_certificate : typing.Optional[str]
            PEM-encoded server certificate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerCert]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/servercerts",
            method="POST",
            json={
                "rootCertificate": root_certificate,
                "intermediateChain": convert_and_respect_annotation_metadata(
                    object_=intermediate_chain, annotation=BaseServerCertIntermediateChain, direction="write"
                ),
                "serverCertificate": server_certificate,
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
                    ServerCert,
                    parse_obj_as(
                        type_=ServerCert,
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

    def update_dfsp_server_certs(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[BaseServerCertIntermediateChain] = OMIT,
        server_certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ServerCert]:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded root CA certificate

        intermediate_chain : typing.Optional[BaseServerCertIntermediateChain]
            PEM-encoded intermediate chain certificates (string or array of strings)

        server_certificate : typing.Optional[str]
            PEM-encoded server certificate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerCert]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/servercerts",
            method="PUT",
            json={
                "rootCertificate": root_certificate,
                "intermediateChain": convert_and_respect_annotation_metadata(
                    object_=intermediate_chain, annotation=BaseServerCertIntermediateChain, direction="write"
                ),
                "serverCertificate": server_certificate,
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
                    ServerCert,
                    parse_obj_as(
                        type_=ServerCert,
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

    def delete_dfsp_server_certs(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/servercerts",
            method="DELETE",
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


class AsyncRawDfspServerCertificatesConfigurationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_dfsp_server_certs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[DfspServerCert]]:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[DfspServerCert]]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            "dfsps/servercerts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DfspServerCert],
                    parse_obj_as(
                        type_=typing.List[DfspServerCert],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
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

    async def get_dfsp_server_certs(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ServerCert]:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerCert]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/servercerts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerCert,
                    parse_obj_as(
                        type_=ServerCert,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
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

    async def create_dfsp_server_certs(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[BaseServerCertIntermediateChain] = OMIT,
        server_certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ServerCert]:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded root CA certificate

        intermediate_chain : typing.Optional[BaseServerCertIntermediateChain]
            PEM-encoded intermediate chain certificates (string or array of strings)

        server_certificate : typing.Optional[str]
            PEM-encoded server certificate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerCert]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/servercerts",
            method="POST",
            json={
                "rootCertificate": root_certificate,
                "intermediateChain": convert_and_respect_annotation_metadata(
                    object_=intermediate_chain, annotation=BaseServerCertIntermediateChain, direction="write"
                ),
                "serverCertificate": server_certificate,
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
                    ServerCert,
                    parse_obj_as(
                        type_=ServerCert,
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

    async def update_dfsp_server_certs(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[BaseServerCertIntermediateChain] = OMIT,
        server_certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ServerCert]:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded root CA certificate

        intermediate_chain : typing.Optional[BaseServerCertIntermediateChain]
            PEM-encoded intermediate chain certificates (string or array of strings)

        server_certificate : typing.Optional[str]
            PEM-encoded server certificate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerCert]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/servercerts",
            method="PUT",
            json={
                "rootCertificate": root_certificate,
                "intermediateChain": convert_and_respect_annotation_metadata(
                    object_=intermediate_chain, annotation=BaseServerCertIntermediateChain, direction="write"
                ),
                "serverCertificate": server_certificate,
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
                    ServerCert,
                    parse_obj_as(
                        type_=ServerCert,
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

    async def delete_dfsp_server_certs(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/servercerts",
            method="DELETE",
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
