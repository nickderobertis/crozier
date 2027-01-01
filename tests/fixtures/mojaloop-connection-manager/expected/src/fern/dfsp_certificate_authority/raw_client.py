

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
from ..errors.bad_request_error import BadRequestError
from ..types.ca_info import CaInfo
from ..types.validation_list import ValidationList
from ..types.validation_state import ValidationState
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDfspCertificateAuthorityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_dfs_pca(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CaInfo]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CaInfo]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/ca",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CaInfo,
                    parse_obj_as(
                        type_=CaInfo,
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

    def set_dfs_pca(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[str] = OMIT,
        private_key: typing.Optional[str] = OMIT,
        validations: typing.Optional[ValidationList] = OMIT,
        validation_state: typing.Optional[ValidationState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CaInfo]:
        """
        Saves the DFSP certificates. Both parameters are optional. It replaces the previous CA if there was one.

        * rootCertificate: a root certificate used by the DFSP. Can be a self-signed certificate, or a globally trusted CA like Digicert.
        * intermediateChain: list of intermediate certificates.

        The following combinations are possible

        * no rootCertificate and no intermediateChain: The DFSP uses a trusted CA to sign its certificates.
        * rootCertificate and no intermediateChain: The DFSP uses a self-signed CA to sign its certificates.
        * no rootCertificate and intermediateChain: The DFSP uses a chain of intermediate certificates ultimately signed by a trusted CA to sign its certificates.
        * rootCertificate and intermediateChain: The DFSP uses a chain of intermediate certificates ultimately signed by a self-signed CA to sign its certificates.

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded certificate

        intermediate_chain : typing.Optional[str]
            PEM-encoded certificate

        private_key : typing.Optional[str]
            PEM-encoded private key

        validations : typing.Optional[ValidationList]

        validation_state : typing.Optional[ValidationState]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CaInfo]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/ca",
            method="POST",
            json={
                "rootCertificate": root_certificate,
                "intermediateChain": intermediate_chain,
                "privateKey": private_key,
                "validations": convert_and_respect_annotation_metadata(
                    object_=validations, annotation=ValidationList, direction="write"
                ),
                "validationState": validation_state,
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
                    CaInfo,
                    parse_obj_as(
                        type_=CaInfo,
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


class AsyncRawDfspCertificateAuthorityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_dfs_pca(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CaInfo]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CaInfo]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/ca",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CaInfo,
                    parse_obj_as(
                        type_=CaInfo,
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

    async def set_dfs_pca(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[str] = OMIT,
        private_key: typing.Optional[str] = OMIT,
        validations: typing.Optional[ValidationList] = OMIT,
        validation_state: typing.Optional[ValidationState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CaInfo]:
        """
        Saves the DFSP certificates. Both parameters are optional. It replaces the previous CA if there was one.

        * rootCertificate: a root certificate used by the DFSP. Can be a self-signed certificate, or a globally trusted CA like Digicert.
        * intermediateChain: list of intermediate certificates.

        The following combinations are possible

        * no rootCertificate and no intermediateChain: The DFSP uses a trusted CA to sign its certificates.
        * rootCertificate and no intermediateChain: The DFSP uses a self-signed CA to sign its certificates.
        * no rootCertificate and intermediateChain: The DFSP uses a chain of intermediate certificates ultimately signed by a trusted CA to sign its certificates.
        * rootCertificate and intermediateChain: The DFSP uses a chain of intermediate certificates ultimately signed by a self-signed CA to sign its certificates.

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded certificate

        intermediate_chain : typing.Optional[str]
            PEM-encoded certificate

        private_key : typing.Optional[str]
            PEM-encoded private key

        validations : typing.Optional[ValidationList]

        validation_state : typing.Optional[ValidationState]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CaInfo]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/ca",
            method="POST",
            json={
                "rootCertificate": root_certificate,
                "intermediateChain": intermediate_chain,
                "privateKey": private_key,
                "validations": convert_and_respect_annotation_metadata(
                    object_=validations, annotation=ValidationList, direction="write"
                ),
                "validationState": validation_state,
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
                    CaInfo,
                    parse_obj_as(
                        type_=CaInfo,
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
