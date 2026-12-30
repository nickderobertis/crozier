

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
from ..errors.not_found_error import NotFoundError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.clerk_errors import ClerkErrors
from ..types.email_sms_templates_list_sorted_by_position_response import EmailSmsTemplatesListSortedByPositionResponse
from ..types.email_sms_templates_preview_template_response import EmailSmsTemplatesPreviewTemplateResponse
from ..types.template import Template
from .types.email_sms_templates_get_template_details_request_template_type import (
    EmailSmsTemplatesGetTemplateDetailsRequestTemplateType,
)
from .types.email_sms_templates_list_sorted_by_position_request_template_type import (
    EmailSmsTemplatesListSortedByPositionRequestTemplateType,
)
from .types.email_sms_templates_revert_template_request_template_type import (
    EmailSmsTemplatesRevertTemplateRequestTemplateType,
)
from .types.email_sms_templates_toggle_delivery_by_type_and_slug_request_template_type import (
    EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType,
)
from .types.email_sms_templates_update_template_by_type_and_slug_request_template_type import (
    EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEmailSmsTemplatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def email_sms_templates_list_sorted_by_position(
        self,
        template_type: EmailSmsTemplatesListSortedByPositionRequestTemplateType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EmailSmsTemplatesListSortedByPositionResponse]:
        """
        Returns a list of all templates.
        The templates are returned sorted by position.

        Parameters
        ----------
        template_type : EmailSmsTemplatesListSortedByPositionRequestTemplateType
            The type of templates to list (email or SMS)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmailSmsTemplatesListSortedByPositionResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EmailSmsTemplatesListSortedByPositionResponse,
                    parse_obj_as(
                        type_=EmailSmsTemplatesListSortedByPositionResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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

    def email_sms_templates_get_template_details(
        self,
        template_type: EmailSmsTemplatesGetTemplateDetailsRequestTemplateType,
        slug: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Template]:
        """
        Returns the details of a template

        Parameters
        ----------
        template_type : EmailSmsTemplatesGetTemplateDetailsRequestTemplateType
            The type of templates to retrieve (email or SMS)

        slug : str
            The slug (i.e. machine-friendly name) of the template to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Template]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}/{encode_path_param(slug)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Template,
                    parse_obj_as(
                        type_=Template,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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

    def email_sms_templates_update_template_by_type_and_slug(
        self,
        template_type: EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType,
        slug: str,
        *,
        name: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        markup: typing.Optional[str] = OMIT,
        body: typing.Optional[str] = OMIT,
        delivered_by_clerk: typing.Optional[bool] = OMIT,
        from_email_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Template]:
        """
        Updates the existing template of the given type and slug

        Parameters
        ----------
        template_type : EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType
            The type of template to update

        slug : str
            The slug of the template to update

        name : typing.Optional[str]
            The user-friendly name of the template

        subject : typing.Optional[str]
            The email subject.
            Applicable only to email templates.

        markup : typing.Optional[str]
            The editor markup used to generate the body of the template

        body : typing.Optional[str]
            The template body before variable interpolation

        delivered_by_clerk : typing.Optional[bool]
            Whether Clerk should deliver emails or SMS messages based on the current template

        from_email_name : typing.Optional[str]
            The local part of the From email address that will be used for emails.
            For example, in the address 'hello@example.com', the local part is 'hello'.
            Applicable only to email templates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Template]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}/{encode_path_param(slug)}",
            method="PUT",
            json={
                "name": name,
                "subject": subject,
                "markup": markup,
                "body": body,
                "delivered_by_clerk": delivered_by_clerk,
                "from_email_name": from_email_name,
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
                    Template,
                    parse_obj_as(
                        type_=Template,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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

    def email_sms_templates_revert_template(
        self,
        template_type: EmailSmsTemplatesRevertTemplateRequestTemplateType,
        slug: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Template]:
        """
        Reverts an updated template to its default state

        Parameters
        ----------
        template_type : EmailSmsTemplatesRevertTemplateRequestTemplateType
            The type of template to revert

        slug : str
            The slug of the template to revert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Template]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}/{encode_path_param(slug)}/revert",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Template,
                    parse_obj_as(
                        type_=Template,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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

    def email_sms_templates_preview_template(
        self,
        template_type: str,
        slug: str,
        *,
        subject: typing.Optional[str] = OMIT,
        body: typing.Optional[str] = OMIT,
        from_email_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EmailSmsTemplatesPreviewTemplateResponse]:
        """
        Returns a preview of a template for a given template_type, slug and body

        Parameters
        ----------
        template_type : str
            The type of template to preview

        slug : str
            The slug of the template to preview

        subject : typing.Optional[str]
            The email subject.
            Applicable only to email templates.

        body : typing.Optional[str]
            The template body before variable interpolation

        from_email_name : typing.Optional[str]
            The local part of the From email address that will be used for emails.
            For example, in the address 'hello@example.com', the local part is 'hello'.
            Applicable only to email templates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmailSmsTemplatesPreviewTemplateResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}/{encode_path_param(slug)}/preview",
            method="POST",
            json={
                "subject": subject,
                "body": body,
                "from_email_name": from_email_name,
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
                    EmailSmsTemplatesPreviewTemplateResponse,
                    parse_obj_as(
                        type_=EmailSmsTemplatesPreviewTemplateResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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

    def email_sms_templates_toggle_delivery_by_type_and_slug(
        self,
        template_type: EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType,
        slug: str,
        *,
        delivered_by_clerk: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Template]:
        """
        Toggles the delivery by Clerk for a template of a given type and slug.
        If disabled, Clerk will not deliver the resulting email or SMS.
        The app developer will need to listen to the `email.created` or `sms.created` webhooks in order to handle delivery themselves.

        Parameters
        ----------
        template_type : EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType
            The type of template to toggle delivery for

        slug : str
            The slug of the template for which to toggle delivery

        delivered_by_clerk : typing.Optional[bool]
            Whether Clerk should deliver emails or SMS messages based on the current template

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Template]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}/{encode_path_param(slug)}/toggle_delivery",
            method="POST",
            json={
                "delivered_by_clerk": delivered_by_clerk,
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
                    Template,
                    parse_obj_as(
                        type_=Template,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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


class AsyncRawEmailSmsTemplatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def email_sms_templates_list_sorted_by_position(
        self,
        template_type: EmailSmsTemplatesListSortedByPositionRequestTemplateType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EmailSmsTemplatesListSortedByPositionResponse]:
        """
        Returns a list of all templates.
        The templates are returned sorted by position.

        Parameters
        ----------
        template_type : EmailSmsTemplatesListSortedByPositionRequestTemplateType
            The type of templates to list (email or SMS)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmailSmsTemplatesListSortedByPositionResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EmailSmsTemplatesListSortedByPositionResponse,
                    parse_obj_as(
                        type_=EmailSmsTemplatesListSortedByPositionResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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

    async def email_sms_templates_get_template_details(
        self,
        template_type: EmailSmsTemplatesGetTemplateDetailsRequestTemplateType,
        slug: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Template]:
        """
        Returns the details of a template

        Parameters
        ----------
        template_type : EmailSmsTemplatesGetTemplateDetailsRequestTemplateType
            The type of templates to retrieve (email or SMS)

        slug : str
            The slug (i.e. machine-friendly name) of the template to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Template]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}/{encode_path_param(slug)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Template,
                    parse_obj_as(
                        type_=Template,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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

    async def email_sms_templates_update_template_by_type_and_slug(
        self,
        template_type: EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType,
        slug: str,
        *,
        name: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        markup: typing.Optional[str] = OMIT,
        body: typing.Optional[str] = OMIT,
        delivered_by_clerk: typing.Optional[bool] = OMIT,
        from_email_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Template]:
        """
        Updates the existing template of the given type and slug

        Parameters
        ----------
        template_type : EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType
            The type of template to update

        slug : str
            The slug of the template to update

        name : typing.Optional[str]
            The user-friendly name of the template

        subject : typing.Optional[str]
            The email subject.
            Applicable only to email templates.

        markup : typing.Optional[str]
            The editor markup used to generate the body of the template

        body : typing.Optional[str]
            The template body before variable interpolation

        delivered_by_clerk : typing.Optional[bool]
            Whether Clerk should deliver emails or SMS messages based on the current template

        from_email_name : typing.Optional[str]
            The local part of the From email address that will be used for emails.
            For example, in the address 'hello@example.com', the local part is 'hello'.
            Applicable only to email templates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Template]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}/{encode_path_param(slug)}",
            method="PUT",
            json={
                "name": name,
                "subject": subject,
                "markup": markup,
                "body": body,
                "delivered_by_clerk": delivered_by_clerk,
                "from_email_name": from_email_name,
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
                    Template,
                    parse_obj_as(
                        type_=Template,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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

    async def email_sms_templates_revert_template(
        self,
        template_type: EmailSmsTemplatesRevertTemplateRequestTemplateType,
        slug: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Template]:
        """
        Reverts an updated template to its default state

        Parameters
        ----------
        template_type : EmailSmsTemplatesRevertTemplateRequestTemplateType
            The type of template to revert

        slug : str
            The slug of the template to revert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Template]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}/{encode_path_param(slug)}/revert",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Template,
                    parse_obj_as(
                        type_=Template,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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

    async def email_sms_templates_preview_template(
        self,
        template_type: str,
        slug: str,
        *,
        subject: typing.Optional[str] = OMIT,
        body: typing.Optional[str] = OMIT,
        from_email_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EmailSmsTemplatesPreviewTemplateResponse]:
        """
        Returns a preview of a template for a given template_type, slug and body

        Parameters
        ----------
        template_type : str
            The type of template to preview

        slug : str
            The slug of the template to preview

        subject : typing.Optional[str]
            The email subject.
            Applicable only to email templates.

        body : typing.Optional[str]
            The template body before variable interpolation

        from_email_name : typing.Optional[str]
            The local part of the From email address that will be used for emails.
            For example, in the address 'hello@example.com', the local part is 'hello'.
            Applicable only to email templates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmailSmsTemplatesPreviewTemplateResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}/{encode_path_param(slug)}/preview",
            method="POST",
            json={
                "subject": subject,
                "body": body,
                "from_email_name": from_email_name,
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
                    EmailSmsTemplatesPreviewTemplateResponse,
                    parse_obj_as(
                        type_=EmailSmsTemplatesPreviewTemplateResponse,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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

    async def email_sms_templates_toggle_delivery_by_type_and_slug(
        self,
        template_type: EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType,
        slug: str,
        *,
        delivered_by_clerk: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Template]:
        """
        Toggles the delivery by Clerk for a template of a given type and slug.
        If disabled, Clerk will not deliver the resulting email or SMS.
        The app developer will need to listen to the `email.created` or `sms.created` webhooks in order to handle delivery themselves.

        Parameters
        ----------
        template_type : EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType
            The type of template to toggle delivery for

        slug : str
            The slug of the template for which to toggle delivery

        delivered_by_clerk : typing.Optional[bool]
            Whether Clerk should deliver emails or SMS messages based on the current template

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Template]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"templates/{encode_path_param(template_type)}/{encode_path_param(slug)}/toggle_delivery",
            method="POST",
            json={
                "delivered_by_clerk": delivered_by_clerk,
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
                    Template,
                    parse_obj_as(
                        type_=Template,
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
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClerkErrors,
                        parse_obj_as(
                            type_=ClerkErrors,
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
