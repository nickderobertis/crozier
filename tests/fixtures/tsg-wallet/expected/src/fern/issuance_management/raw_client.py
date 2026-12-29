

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
from ..errors.forbidden_error import ForbiddenError
from ..types.authorized_request_params import AuthorizedRequestParams
from ..types.credential_offer_grants import CredentialOfferGrants
from ..types.credential_offer_status import CredentialOfferStatus
from ..types.credentials_dto import CredentialsDto
from ..types.error_dto import ErrorDto
from .types.issuance_management_controller_list_offers_request_order import (
    IssuanceManagementControllerListOffersRequestOrder,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawIssuanceManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def issuance_management_controller_request_dcp_credential(
        self,
        *,
        issuer_id: str,
        pre_authorized_code: str,
        credential_type: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Requests a new credential via the Decentralized Claims Protocol

        Parameters
        ----------
        issuer_id : str

        pre_authorized_code : str

        credential_type : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/issuance/request/dcp",
            method="POST",
            json={
                "issuerId": issuer_id,
                "preAuthorizedCode": pre_authorized_code,
                "credentialType": credential_type,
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
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    def issuance_management_controller_request_oid4vci_credential(
        self,
        *,
        issuer_url: str,
        pre_authorized_code: typing.Optional[str] = OMIT,
        authorized: typing.Optional[AuthorizedRequestParams] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CredentialsDto]]:
        """
        Requests a new credential via the OpenID 4 Verifiable Credential Issuance protocol.

        Parameters
        ----------
        issuer_url : str

        pre_authorized_code : typing.Optional[str]

        authorized : typing.Optional[AuthorizedRequestParams]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CredentialsDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/issuance/request/oid4vci",
            method="POST",
            json={
                "issuerUrl": issuer_url,
                "preAuthorizedCode": pre_authorized_code,
                "authorized": convert_and_respect_annotation_metadata(
                    object_=authorized, annotation=AuthorizedRequestParams, direction="write"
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
                    typing.List[CredentialsDto],
                    parse_obj_as(
                        type_=typing.List[CredentialsDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    def issuance_management_controller_list_offers(
        self,
        *,
        order: typing.Optional[IssuanceManagementControllerListOffersRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CredentialOfferStatus]]:
        """
        Retrieves all credentials offered this wallet has offered to holders

        Parameters
        ----------
        order : typing.Optional[IssuanceManagementControllerListOffersRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CredentialOfferStatus]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/issuance/offers",
            method="GET",
            params={
                "order": order,
                "order_by": order_by,
                "page": page,
                "per_page": per_page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CredentialOfferStatus],
                    parse_obj_as(
                        type_=typing.List[CredentialOfferStatus],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    def issuance_management_controller_offer_endpoint(
        self,
        *,
        credential_issuer: str,
        credential_configuration_ids: typing.Sequence[str],
        mobile: typing.Optional[bool] = None,
        grants: typing.Optional[CredentialOfferGrants] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CredentialOfferStatus]:
        """
        Creates a new credential offer

        Parameters
        ----------
        credential_issuer : str

        credential_configuration_ids : typing.Sequence[str]

        mobile : typing.Optional[bool]
            Whether the offer is for mobile or server applications

        grants : typing.Optional[CredentialOfferGrants]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialOfferStatus]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/issuance/offers",
            method="POST",
            params={
                "mobile": mobile,
            },
            json={
                "credential_issuer": credential_issuer,
                "credential_configuration_ids": credential_configuration_ids,
                "grants": convert_and_respect_annotation_metadata(
                    object_=grants, annotation=CredentialOfferGrants, direction="write"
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
                    CredentialOfferStatus,
                    parse_obj_as(
                        type_=CredentialOfferStatus,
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

    def issuance_management_controller_list_general_offers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[CredentialOfferStatus]]:
        """
        Retrieves a specific credential offer

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CredentialOfferStatus]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/management/issuance/offers/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CredentialOfferStatus],
                    parse_obj_as(
                        type_=typing.List[CredentialOfferStatus],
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

    def issuance_management_controller_public_offer_endpoint(
        self,
        *,
        credential_issuer: str,
        credential_configuration_ids: typing.Sequence[str],
        mobile: typing.Optional[bool] = None,
        grants: typing.Optional[CredentialOfferGrants] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CredentialOfferStatus]:
        """
        Creates a new credential offer, allowed for unauthenticated requests

        Parameters
        ----------
        credential_issuer : str

        credential_configuration_ids : typing.Sequence[str]

        mobile : typing.Optional[bool]
            Whether the offer is for mobile or server applications

        grants : typing.Optional[CredentialOfferGrants]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialOfferStatus]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/issuance/offers/public",
            method="POST",
            params={
                "mobile": mobile,
            },
            json={
                "credential_issuer": credential_issuer,
                "credential_configuration_ids": credential_configuration_ids,
                "grants": convert_and_respect_annotation_metadata(
                    object_=grants, annotation=CredentialOfferGrants, direction="write"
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
                    CredentialOfferStatus,
                    parse_obj_as(
                        type_=CredentialOfferStatus,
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

    def issuance_management_controller_revoke_offer(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CredentialOfferStatus]:
        """
        Revokes an existing credential offer, so that it cannot be used anymore by the holder

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CredentialOfferStatus]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/management/issuance/offers/{encode_path_param(id)}/revoke",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialOfferStatus,
                    parse_obj_as(
                        type_=CredentialOfferStatus,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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


class AsyncRawIssuanceManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def issuance_management_controller_request_dcp_credential(
        self,
        *,
        issuer_id: str,
        pre_authorized_code: str,
        credential_type: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Requests a new credential via the Decentralized Claims Protocol

        Parameters
        ----------
        issuer_id : str

        pre_authorized_code : str

        credential_type : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/issuance/request/dcp",
            method="POST",
            json={
                "issuerId": issuer_id,
                "preAuthorizedCode": pre_authorized_code,
                "credentialType": credential_type,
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
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    async def issuance_management_controller_request_oid4vci_credential(
        self,
        *,
        issuer_url: str,
        pre_authorized_code: typing.Optional[str] = OMIT,
        authorized: typing.Optional[AuthorizedRequestParams] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CredentialsDto]]:
        """
        Requests a new credential via the OpenID 4 Verifiable Credential Issuance protocol.

        Parameters
        ----------
        issuer_url : str

        pre_authorized_code : typing.Optional[str]

        authorized : typing.Optional[AuthorizedRequestParams]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CredentialsDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/issuance/request/oid4vci",
            method="POST",
            json={
                "issuerUrl": issuer_url,
                "preAuthorizedCode": pre_authorized_code,
                "authorized": convert_and_respect_annotation_metadata(
                    object_=authorized, annotation=AuthorizedRequestParams, direction="write"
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
                    typing.List[CredentialsDto],
                    parse_obj_as(
                        type_=typing.List[CredentialsDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    async def issuance_management_controller_list_offers(
        self,
        *,
        order: typing.Optional[IssuanceManagementControllerListOffersRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CredentialOfferStatus]]:
        """
        Retrieves all credentials offered this wallet has offered to holders

        Parameters
        ----------
        order : typing.Optional[IssuanceManagementControllerListOffersRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CredentialOfferStatus]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/issuance/offers",
            method="GET",
            params={
                "order": order,
                "order_by": order_by,
                "page": page,
                "per_page": per_page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CredentialOfferStatus],
                    parse_obj_as(
                        type_=typing.List[CredentialOfferStatus],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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

    async def issuance_management_controller_offer_endpoint(
        self,
        *,
        credential_issuer: str,
        credential_configuration_ids: typing.Sequence[str],
        mobile: typing.Optional[bool] = None,
        grants: typing.Optional[CredentialOfferGrants] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CredentialOfferStatus]:
        """
        Creates a new credential offer

        Parameters
        ----------
        credential_issuer : str

        credential_configuration_ids : typing.Sequence[str]

        mobile : typing.Optional[bool]
            Whether the offer is for mobile or server applications

        grants : typing.Optional[CredentialOfferGrants]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialOfferStatus]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/issuance/offers",
            method="POST",
            params={
                "mobile": mobile,
            },
            json={
                "credential_issuer": credential_issuer,
                "credential_configuration_ids": credential_configuration_ids,
                "grants": convert_and_respect_annotation_metadata(
                    object_=grants, annotation=CredentialOfferGrants, direction="write"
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
                    CredentialOfferStatus,
                    parse_obj_as(
                        type_=CredentialOfferStatus,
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

    async def issuance_management_controller_list_general_offers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[CredentialOfferStatus]]:
        """
        Retrieves a specific credential offer

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CredentialOfferStatus]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/management/issuance/offers/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CredentialOfferStatus],
                    parse_obj_as(
                        type_=typing.List[CredentialOfferStatus],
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

    async def issuance_management_controller_public_offer_endpoint(
        self,
        *,
        credential_issuer: str,
        credential_configuration_ids: typing.Sequence[str],
        mobile: typing.Optional[bool] = None,
        grants: typing.Optional[CredentialOfferGrants] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CredentialOfferStatus]:
        """
        Creates a new credential offer, allowed for unauthenticated requests

        Parameters
        ----------
        credential_issuer : str

        credential_configuration_ids : typing.Sequence[str]

        mobile : typing.Optional[bool]
            Whether the offer is for mobile or server applications

        grants : typing.Optional[CredentialOfferGrants]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialOfferStatus]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/issuance/offers/public",
            method="POST",
            params={
                "mobile": mobile,
            },
            json={
                "credential_issuer": credential_issuer,
                "credential_configuration_ids": credential_configuration_ids,
                "grants": convert_and_respect_annotation_metadata(
                    object_=grants, annotation=CredentialOfferGrants, direction="write"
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
                    CredentialOfferStatus,
                    parse_obj_as(
                        type_=CredentialOfferStatus,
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

    async def issuance_management_controller_revoke_offer(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CredentialOfferStatus]:
        """
        Revokes an existing credential offer, so that it cannot be used anymore by the holder

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CredentialOfferStatus]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/management/issuance/offers/{encode_path_param(id)}/revoke",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CredentialOfferStatus,
                    parse_obj_as(
                        type_=CredentialOfferStatus,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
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
