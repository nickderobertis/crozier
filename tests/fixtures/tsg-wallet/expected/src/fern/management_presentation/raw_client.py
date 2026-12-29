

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
from ..types.error_dto import ErrorDto
from ..types.presentation_definition import PresentationDefinition
from ..types.scope_dto import ScopeDto
from ..types.verified_credential_status import VerifiedCredentialStatus
from .types.presentation_management_controller_get_scopes_request_order import (
    PresentationManagementControllerGetScopesRequestOrder,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawManagementPresentationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def presentation_management_controller_status(
        self,
        *,
        status_list_credential: str,
        status_list_index: str,
        optional_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VerifiedCredentialStatus]:
        """
        Get the status of a credential

        Parameters
        ----------
        status_list_credential : str

        status_list_index : str

        optional_field : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerifiedCredentialStatus]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/presentation/status",
            method="POST",
            json={
                "statusListCredential": status_list_credential,
                "statusListIndex": status_list_index,
                "optionalField": optional_field,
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
                    VerifiedCredentialStatus,
                    parse_obj_as(
                        type_=VerifiedCredentialStatus,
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

    def presentation_management_controller_get_scopes(
        self,
        *,
        order: typing.Optional[PresentationManagementControllerGetScopesRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ScopeDto]]:
        """
        Get all defined scopes

        Parameters
        ----------
        order : typing.Optional[PresentationManagementControllerGetScopesRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ScopeDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/presentation/scopes",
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
                    typing.List[ScopeDto],
                    parse_obj_as(
                        type_=typing.List[ScopeDto],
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

    def presentation_management_controller_add_scope(
        self,
        *,
        alias: str,
        discriminator: str,
        description: str,
        presentation_definition: PresentationDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ScopeDto]:
        """
        Add a new scope definition to the wallet

        Parameters
        ----------
        alias : str

        discriminator : str

        description : str

        presentation_definition : PresentationDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ScopeDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/presentation/scopes",
            method="POST",
            json={
                "alias": alias,
                "discriminator": discriminator,
                "description": description,
                "presentationDefinition": convert_and_respect_annotation_metadata(
                    object_=presentation_definition, annotation=PresentationDefinition, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ScopeDto,
                    parse_obj_as(
                        type_=ScopeDto,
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

    def presentation_management_controller_update_scope(
        self,
        id: str,
        *,
        alias: str,
        discriminator: str,
        description: str,
        presentation_definition: PresentationDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ScopeDto]:
        """
        Update an existing scope definition in the wallet

        Parameters
        ----------
        id : str

        alias : str

        discriminator : str

        description : str

        presentation_definition : PresentationDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ScopeDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/management/presentation/scopes/{encode_path_param(id)}",
            method="PUT",
            json={
                "alias": alias,
                "discriminator": discriminator,
                "description": description,
                "presentationDefinition": convert_and_respect_annotation_metadata(
                    object_=presentation_definition, annotation=PresentationDefinition, direction="write"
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
                    ScopeDto,
                    parse_obj_as(
                        type_=ScopeDto,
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

    def presentation_management_controller_delete_scope(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete an existing scope definition from the wallet

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/management/presentation/scopes/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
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


class AsyncRawManagementPresentationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def presentation_management_controller_status(
        self,
        *,
        status_list_credential: str,
        status_list_index: str,
        optional_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VerifiedCredentialStatus]:
        """
        Get the status of a credential

        Parameters
        ----------
        status_list_credential : str

        status_list_index : str

        optional_field : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerifiedCredentialStatus]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/presentation/status",
            method="POST",
            json={
                "statusListCredential": status_list_credential,
                "statusListIndex": status_list_index,
                "optionalField": optional_field,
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
                    VerifiedCredentialStatus,
                    parse_obj_as(
                        type_=VerifiedCredentialStatus,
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

    async def presentation_management_controller_get_scopes(
        self,
        *,
        order: typing.Optional[PresentationManagementControllerGetScopesRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ScopeDto]]:
        """
        Get all defined scopes

        Parameters
        ----------
        order : typing.Optional[PresentationManagementControllerGetScopesRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ScopeDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/presentation/scopes",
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
                    typing.List[ScopeDto],
                    parse_obj_as(
                        type_=typing.List[ScopeDto],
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

    async def presentation_management_controller_add_scope(
        self,
        *,
        alias: str,
        discriminator: str,
        description: str,
        presentation_definition: PresentationDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ScopeDto]:
        """
        Add a new scope definition to the wallet

        Parameters
        ----------
        alias : str

        discriminator : str

        description : str

        presentation_definition : PresentationDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ScopeDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/presentation/scopes",
            method="POST",
            json={
                "alias": alias,
                "discriminator": discriminator,
                "description": description,
                "presentationDefinition": convert_and_respect_annotation_metadata(
                    object_=presentation_definition, annotation=PresentationDefinition, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ScopeDto,
                    parse_obj_as(
                        type_=ScopeDto,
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

    async def presentation_management_controller_update_scope(
        self,
        id: str,
        *,
        alias: str,
        discriminator: str,
        description: str,
        presentation_definition: PresentationDefinition,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ScopeDto]:
        """
        Update an existing scope definition in the wallet

        Parameters
        ----------
        id : str

        alias : str

        discriminator : str

        description : str

        presentation_definition : PresentationDefinition

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ScopeDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/management/presentation/scopes/{encode_path_param(id)}",
            method="PUT",
            json={
                "alias": alias,
                "discriminator": discriminator,
                "description": description,
                "presentationDefinition": convert_and_respect_annotation_metadata(
                    object_=presentation_definition, annotation=PresentationDefinition, direction="write"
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
                    ScopeDto,
                    parse_obj_as(
                        type_=ScopeDto,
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

    async def presentation_management_controller_delete_scope(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an existing scope definition from the wallet

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/management/presentation/scopes/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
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
