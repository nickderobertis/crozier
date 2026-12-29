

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
from ..errors.not_found_error import NotFoundError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.form_integration import FormIntegration
from ..types.integration_event import IntegrationEvent
from .types.delete_open_forms_form_integrations_integrationid_response import (
    DeleteOpenFormsFormIntegrationsIntegrationidResponse,
)
from .types.post_open_forms_form_integrations_request_data import PostOpenFormsFormIntegrationsRequestData
from .types.post_open_forms_form_integrations_request_integration_id import (
    PostOpenFormsFormIntegrationsRequestIntegrationId,
)
from .types.post_open_forms_form_integrations_request_status import PostOpenFormsFormIntegrationsRequestStatus
from .types.post_open_forms_form_integrations_response import PostOpenFormsFormIntegrationsResponse
from .types.put_open_forms_form_integrations_integrationid_request_data import (
    PutOpenFormsFormIntegrationsIntegrationidRequestData,
)
from .types.put_open_forms_form_integrations_integrationid_request_integration_id import (
    PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId,
)
from .types.put_open_forms_form_integrations_integrationid_request_status import (
    PutOpenFormsFormIntegrationsIntegrationidRequestStatus,
)
from .types.put_open_forms_form_integrations_integrationid_response import (
    PutOpenFormsFormIntegrationsIntegrationidResponse,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawIntegrationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_form_integrations(
        self, form: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FormIntegration]]:
        """
        List all integrations configured for a form. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FormIntegration]]
            Successful
        """
        _response = self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(form)}/integrations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FormIntegration],
                    parse_obj_as(
                        type_=typing.List[FormIntegration],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def create_webhook_integration(
        self,
        form: float,
        *,
        integration_id: PostOpenFormsFormIntegrationsRequestIntegrationId,
        data: PostOpenFormsFormIntegrationsRequestData,
        status: typing.Optional[PostOpenFormsFormIntegrationsRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostOpenFormsFormIntegrationsResponse]:
        """
        Create a new generic webhook or provider-specific Make integration for a form. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integration_id : PostOpenFormsFormIntegrationsRequestIntegrationId
            Use "webhook" for a generic webhook or "make" for the official OpnForm app on Make

        data : PostOpenFormsFormIntegrationsRequestData

        status : typing.Optional[PostOpenFormsFormIntegrationsRequestStatus]
            The initial status of the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostOpenFormsFormIntegrationsResponse]
            Webhook created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(form)}/integrations",
            method="POST",
            json={
                "integration_id": integration_id,
                "status": status,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=PostOpenFormsFormIntegrationsRequestData, direction="write"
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
                    PostOpenFormsFormIntegrationsResponse,
                    parse_obj_as(
                        type_=PostOpenFormsFormIntegrationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def update_webhook_integration(
        self,
        form: float,
        integrationid: float,
        *,
        integration_id: PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId,
        data: PutOpenFormsFormIntegrationsIntegrationidRequestData,
        status: typing.Optional[PutOpenFormsFormIntegrationsIntegrationidRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PutOpenFormsFormIntegrationsIntegrationidResponse]:
        """
        Update an existing webhook integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        integration_id : PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId
            Must be "webhook"

        data : PutOpenFormsFormIntegrationsIntegrationidRequestData

        status : typing.Optional[PutOpenFormsFormIntegrationsIntegrationidRequestStatus]
            The status of the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PutOpenFormsFormIntegrationsIntegrationidResponse]
            Webhook updated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(form)}/integrations/{encode_path_param(integrationid)}",
            method="PUT",
            json={
                "integration_id": integration_id,
                "status": status,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=PutOpenFormsFormIntegrationsIntegrationidRequestData, direction="write"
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
                    PutOpenFormsFormIntegrationsIntegrationidResponse,
                    parse_obj_as(
                        type_=PutOpenFormsFormIntegrationsIntegrationidResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def delete_webhook_integration(
        self, form: float, integrationid: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteOpenFormsFormIntegrationsIntegrationidResponse]:
        """
        Delete a webhook integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteOpenFormsFormIntegrationsIntegrationidResponse]
            Webhook deleted successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(form)}/integrations/{encode_path_param(integrationid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteOpenFormsFormIntegrationsIntegrationidResponse,
                    parse_obj_as(
                        type_=DeleteOpenFormsFormIntegrationsIntegrationidResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    def list_webhook_events(
        self, form: float, integrationid: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[IntegrationEvent]]:
        """
        List past webhook dispatch events for an integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[IntegrationEvent]]
            Successful
        """
        _response = self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(form)}/integrations/{encode_path_param(integrationid)}/events",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[IntegrationEvent],
                    parse_obj_as(
                        type_=typing.List[IntegrationEvent],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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


class AsyncRawIntegrationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_form_integrations(
        self, form: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FormIntegration]]:
        """
        List all integrations configured for a form. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FormIntegration]]
            Successful
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(form)}/integrations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FormIntegration],
                    parse_obj_as(
                        type_=typing.List[FormIntegration],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def create_webhook_integration(
        self,
        form: float,
        *,
        integration_id: PostOpenFormsFormIntegrationsRequestIntegrationId,
        data: PostOpenFormsFormIntegrationsRequestData,
        status: typing.Optional[PostOpenFormsFormIntegrationsRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostOpenFormsFormIntegrationsResponse]:
        """
        Create a new generic webhook or provider-specific Make integration for a form. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integration_id : PostOpenFormsFormIntegrationsRequestIntegrationId
            Use "webhook" for a generic webhook or "make" for the official OpnForm app on Make

        data : PostOpenFormsFormIntegrationsRequestData

        status : typing.Optional[PostOpenFormsFormIntegrationsRequestStatus]
            The initial status of the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostOpenFormsFormIntegrationsResponse]
            Webhook created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(form)}/integrations",
            method="POST",
            json={
                "integration_id": integration_id,
                "status": status,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=PostOpenFormsFormIntegrationsRequestData, direction="write"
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
                    PostOpenFormsFormIntegrationsResponse,
                    parse_obj_as(
                        type_=PostOpenFormsFormIntegrationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def update_webhook_integration(
        self,
        form: float,
        integrationid: float,
        *,
        integration_id: PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId,
        data: PutOpenFormsFormIntegrationsIntegrationidRequestData,
        status: typing.Optional[PutOpenFormsFormIntegrationsIntegrationidRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PutOpenFormsFormIntegrationsIntegrationidResponse]:
        """
        Update an existing webhook integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        integration_id : PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId
            Must be "webhook"

        data : PutOpenFormsFormIntegrationsIntegrationidRequestData

        status : typing.Optional[PutOpenFormsFormIntegrationsIntegrationidRequestStatus]
            The status of the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PutOpenFormsFormIntegrationsIntegrationidResponse]
            Webhook updated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(form)}/integrations/{encode_path_param(integrationid)}",
            method="PUT",
            json={
                "integration_id": integration_id,
                "status": status,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=PutOpenFormsFormIntegrationsIntegrationidRequestData, direction="write"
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
                    PutOpenFormsFormIntegrationsIntegrationidResponse,
                    parse_obj_as(
                        type_=PutOpenFormsFormIntegrationsIntegrationidResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def delete_webhook_integration(
        self, form: float, integrationid: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteOpenFormsFormIntegrationsIntegrationidResponse]:
        """
        Delete a webhook integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteOpenFormsFormIntegrationsIntegrationidResponse]
            Webhook deleted successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(form)}/integrations/{encode_path_param(integrationid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteOpenFormsFormIntegrationsIntegrationidResponse,
                    parse_obj_as(
                        type_=DeleteOpenFormsFormIntegrationsIntegrationidResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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

    async def list_webhook_events(
        self, form: float, integrationid: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[IntegrationEvent]]:
        """
        List past webhook dispatch events for an integration. Requires `manage-integrations` ability.

        Parameters
        ----------
        form : float
            The ID of the form.

        integrationid : float
            The ID of the integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[IntegrationEvent]]
            Successful
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(form)}/integrations/{encode_path_param(integrationid)}/events",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[IntegrationEvent],
                    parse_obj_as(
                        type_=typing.List[IntegrationEvent],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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
