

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
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..types.error_dto import ErrorDto
from ..types.issue_configuration_dto import IssueConfigurationDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawManagementIssueConfigurationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def issue_configuration_management_controller_get_issue_configurations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[IssueConfigurationDto]]:
        """
        Retrieve all issue configurations registered in this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[IssueConfigurationDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/issue-configurations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[IssueConfigurationDto],
                    parse_obj_as(
                        type_=typing.List[IssueConfigurationDto],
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

    def issue_configuration_management_controller_add_issue_configuration(
        self,
        *,
        id: str,
        credential_type: str,
        proof_type: typing.Optional[str] = OMIT,
        document_url: typing.Optional[str] = OMIT,
        document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        background_image: typing.Optional[str] = OMIT,
        text_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[IssueConfigurationDto]:
        """
        Register a new issue configuration in this wallet

        Parameters
        ----------
        id : str

        credential_type : str

        proof_type : typing.Optional[str]

        document_url : typing.Optional[str]

        document : typing.Optional[typing.Dict[str, typing.Any]]

        schema : typing.Optional[typing.Dict[str, typing.Any]]

        name : typing.Optional[str]

        description : typing.Optional[str]

        background_color : typing.Optional[str]

        background_image : typing.Optional[str]

        text_color : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IssueConfigurationDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/management/issue-configurations",
            method="POST",
            json={
                "id": id,
                "credentialType": credential_type,
                "proofType": proof_type,
                "documentUrl": document_url,
                "document": document,
                "schema": schema,
                "name": name,
                "description": description,
                "backgroundColor": background_color,
                "backgroundImage": background_image,
                "textColor": text_color,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IssueConfigurationDto,
                    parse_obj_as(
                        type_=IssueConfigurationDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if _response.status_code == 409:
                raise ConflictError(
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

    def issue_configuration_management_controller_update_issue_configuration(
        self,
        id_: str,
        *,
        id: str,
        credential_type: str,
        proof_type: typing.Optional[str] = OMIT,
        document_url: typing.Optional[str] = OMIT,
        document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        background_image: typing.Optional[str] = OMIT,
        text_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[IssueConfigurationDto]:
        """
        Update an existing issue configuration in this wallet

        Parameters
        ----------
        id_ : str

        id : str

        credential_type : str

        proof_type : typing.Optional[str]

        document_url : typing.Optional[str]

        document : typing.Optional[typing.Dict[str, typing.Any]]

        schema : typing.Optional[typing.Dict[str, typing.Any]]

        name : typing.Optional[str]

        description : typing.Optional[str]

        background_color : typing.Optional[str]

        background_image : typing.Optional[str]

        text_color : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IssueConfigurationDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/management/issue-configurations/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "credentialType": credential_type,
                "proofType": proof_type,
                "documentUrl": document_url,
                "document": document,
                "schema": schema,
                "name": name,
                "description": description,
                "backgroundColor": background_color,
                "backgroundImage": background_image,
                "textColor": text_color,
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
                    IssueConfigurationDto,
                    parse_obj_as(
                        type_=IssueConfigurationDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if _response.status_code == 404:
                raise NotFoundError(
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

    def issue_configuration_management_controller_delete_issue_configuration(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete an existing issue configuration in this wallet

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
            f"api/management/issue-configurations/{encode_path_param(id)}",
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
            if _response.status_code == 404:
                raise NotFoundError(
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


class AsyncRawManagementIssueConfigurationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def issue_configuration_management_controller_get_issue_configurations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[IssueConfigurationDto]]:
        """
        Retrieve all issue configurations registered in this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[IssueConfigurationDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/issue-configurations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[IssueConfigurationDto],
                    parse_obj_as(
                        type_=typing.List[IssueConfigurationDto],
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

    async def issue_configuration_management_controller_add_issue_configuration(
        self,
        *,
        id: str,
        credential_type: str,
        proof_type: typing.Optional[str] = OMIT,
        document_url: typing.Optional[str] = OMIT,
        document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        background_image: typing.Optional[str] = OMIT,
        text_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[IssueConfigurationDto]:
        """
        Register a new issue configuration in this wallet

        Parameters
        ----------
        id : str

        credential_type : str

        proof_type : typing.Optional[str]

        document_url : typing.Optional[str]

        document : typing.Optional[typing.Dict[str, typing.Any]]

        schema : typing.Optional[typing.Dict[str, typing.Any]]

        name : typing.Optional[str]

        description : typing.Optional[str]

        background_color : typing.Optional[str]

        background_image : typing.Optional[str]

        text_color : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IssueConfigurationDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/management/issue-configurations",
            method="POST",
            json={
                "id": id,
                "credentialType": credential_type,
                "proofType": proof_type,
                "documentUrl": document_url,
                "document": document,
                "schema": schema,
                "name": name,
                "description": description,
                "backgroundColor": background_color,
                "backgroundImage": background_image,
                "textColor": text_color,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IssueConfigurationDto,
                    parse_obj_as(
                        type_=IssueConfigurationDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if _response.status_code == 409:
                raise ConflictError(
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

    async def issue_configuration_management_controller_update_issue_configuration(
        self,
        id_: str,
        *,
        id: str,
        credential_type: str,
        proof_type: typing.Optional[str] = OMIT,
        document_url: typing.Optional[str] = OMIT,
        document: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        schema: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        background_image: typing.Optional[str] = OMIT,
        text_color: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[IssueConfigurationDto]:
        """
        Update an existing issue configuration in this wallet

        Parameters
        ----------
        id_ : str

        id : str

        credential_type : str

        proof_type : typing.Optional[str]

        document_url : typing.Optional[str]

        document : typing.Optional[typing.Dict[str, typing.Any]]

        schema : typing.Optional[typing.Dict[str, typing.Any]]

        name : typing.Optional[str]

        description : typing.Optional[str]

        background_color : typing.Optional[str]

        background_image : typing.Optional[str]

        text_color : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IssueConfigurationDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/management/issue-configurations/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "credentialType": credential_type,
                "proofType": proof_type,
                "documentUrl": document_url,
                "document": document,
                "schema": schema,
                "name": name,
                "description": description,
                "backgroundColor": background_color,
                "backgroundImage": background_image,
                "textColor": text_color,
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
                    IssueConfigurationDto,
                    parse_obj_as(
                        type_=IssueConfigurationDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorDto,
                        parse_obj_as(
                            type_=ErrorDto,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            if _response.status_code == 404:
                raise NotFoundError(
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

    async def issue_configuration_management_controller_delete_issue_configuration(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an existing issue configuration in this wallet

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
            f"api/management/issue-configurations/{encode_path_param(id)}",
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
            if _response.status_code == 404:
                raise NotFoundError(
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
