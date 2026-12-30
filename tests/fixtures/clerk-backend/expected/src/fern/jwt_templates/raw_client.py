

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
from ..errors.not_found_error import NotFoundError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.clerk_errors import ClerkErrors
from ..types.deleted_object import DeletedObject
from ..types.jwt_template import JwtTemplate
from ..types.jwt_templates_list_all_templates_response import JwtTemplatesListAllTemplatesResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawJwtTemplatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def jwt_templates_list_all_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[JwtTemplatesListAllTemplatesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[JwtTemplatesListAllTemplatesResponse]
            List of JWT templates
        """
        _response = self._client_wrapper.httpx_client.request(
            "jwt_templates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    JwtTemplatesListAllTemplatesResponse,
                    parse_obj_as(
                        type_=JwtTemplatesListAllTemplatesResponse,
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

    def jwt_templates_create_template(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        claims: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        lifetime: typing.Optional[float] = OMIT,
        allowed_clock_skew: typing.Optional[float] = OMIT,
        custom_signing_key: typing.Optional[bool] = OMIT,
        signing_algorithm: typing.Optional[str] = OMIT,
        signing_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[JwtTemplate]:
        """
        Create a new JWT template

        Parameters
        ----------
        name : typing.Optional[str]
            JWT template name

        claims : typing.Optional[typing.Dict[str, typing.Any]]
            JWT template claims in JSON format

        lifetime : typing.Optional[float]
            JWT token lifetime

        allowed_clock_skew : typing.Optional[float]
            JWT token allowed clock skew

        custom_signing_key : typing.Optional[bool]
            Whether a custom signing key/algorithm is also provided for this template

        signing_algorithm : typing.Optional[str]
            The custom signing algorithm to use when minting JWTs

        signing_key : typing.Optional[str]
            The custom signing private key to use when minting JWTs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[JwtTemplate]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "jwt_templates",
            method="POST",
            json={
                "name": name,
                "claims": claims,
                "lifetime": lifetime,
                "allowed_clock_skew": allowed_clock_skew,
                "custom_signing_key": custom_signing_key,
                "signing_algorithm": signing_algorithm,
                "signing_key": signing_key,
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
                    JwtTemplate,
                    parse_obj_as(
                        type_=JwtTemplate,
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

    def jwt_templates_get_template_details(
        self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[JwtTemplate]:
        """
        Retrieve the details of a given JWT template

        Parameters
        ----------
        template_id : str
            JWT Template ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[JwtTemplate]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"jwt_templates/{encode_path_param(template_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    JwtTemplate,
                    parse_obj_as(
                        type_=JwtTemplate,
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

    def jwt_templates_delete_template_by_id(
        self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeletedObject]:
        """


        Parameters
        ----------
        template_id : str
            JWT Template ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeletedObject]
            Deleted Object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"jwt_templates/{encode_path_param(template_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeletedObject,
                    parse_obj_as(
                        type_=DeletedObject,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def jwt_templates_update_template_by_id(
        self,
        template_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        claims: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        lifetime: typing.Optional[float] = OMIT,
        allowed_clock_skew: typing.Optional[float] = OMIT,
        custom_signing_key: typing.Optional[bool] = OMIT,
        signing_algorithm: typing.Optional[str] = OMIT,
        signing_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[JwtTemplate]:
        """
        Updates an existing JWT template

        Parameters
        ----------
        template_id : str
            The ID of the JWT template to update

        name : typing.Optional[str]
            JWT template name

        claims : typing.Optional[typing.Dict[str, typing.Any]]
            JWT template claims in JSON format

        lifetime : typing.Optional[float]
            JWT token lifetime

        allowed_clock_skew : typing.Optional[float]
            JWT token allowed clock skew

        custom_signing_key : typing.Optional[bool]
            Whether a custom signing key/algorithm is also provided for this template

        signing_algorithm : typing.Optional[str]
            The custom signing algorithm to use when minting JWTs

        signing_key : typing.Optional[str]
            The custom signing private key to use when minting JWTs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[JwtTemplate]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"jwt_templates/{encode_path_param(template_id)}",
            method="PATCH",
            json={
                "name": name,
                "claims": claims,
                "lifetime": lifetime,
                "allowed_clock_skew": allowed_clock_skew,
                "custom_signing_key": custom_signing_key,
                "signing_algorithm": signing_algorithm,
                "signing_key": signing_key,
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
                    JwtTemplate,
                    parse_obj_as(
                        type_=JwtTemplate,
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


class AsyncRawJwtTemplatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def jwt_templates_list_all_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[JwtTemplatesListAllTemplatesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[JwtTemplatesListAllTemplatesResponse]
            List of JWT templates
        """
        _response = await self._client_wrapper.httpx_client.request(
            "jwt_templates",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    JwtTemplatesListAllTemplatesResponse,
                    parse_obj_as(
                        type_=JwtTemplatesListAllTemplatesResponse,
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

    async def jwt_templates_create_template(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        claims: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        lifetime: typing.Optional[float] = OMIT,
        allowed_clock_skew: typing.Optional[float] = OMIT,
        custom_signing_key: typing.Optional[bool] = OMIT,
        signing_algorithm: typing.Optional[str] = OMIT,
        signing_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[JwtTemplate]:
        """
        Create a new JWT template

        Parameters
        ----------
        name : typing.Optional[str]
            JWT template name

        claims : typing.Optional[typing.Dict[str, typing.Any]]
            JWT template claims in JSON format

        lifetime : typing.Optional[float]
            JWT token lifetime

        allowed_clock_skew : typing.Optional[float]
            JWT token allowed clock skew

        custom_signing_key : typing.Optional[bool]
            Whether a custom signing key/algorithm is also provided for this template

        signing_algorithm : typing.Optional[str]
            The custom signing algorithm to use when minting JWTs

        signing_key : typing.Optional[str]
            The custom signing private key to use when minting JWTs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[JwtTemplate]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "jwt_templates",
            method="POST",
            json={
                "name": name,
                "claims": claims,
                "lifetime": lifetime,
                "allowed_clock_skew": allowed_clock_skew,
                "custom_signing_key": custom_signing_key,
                "signing_algorithm": signing_algorithm,
                "signing_key": signing_key,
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
                    JwtTemplate,
                    parse_obj_as(
                        type_=JwtTemplate,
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

    async def jwt_templates_get_template_details(
        self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[JwtTemplate]:
        """
        Retrieve the details of a given JWT template

        Parameters
        ----------
        template_id : str
            JWT Template ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[JwtTemplate]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"jwt_templates/{encode_path_param(template_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    JwtTemplate,
                    parse_obj_as(
                        type_=JwtTemplate,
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

    async def jwt_templates_delete_template_by_id(
        self, template_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeletedObject]:
        """


        Parameters
        ----------
        template_id : str
            JWT Template ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeletedObject]
            Deleted Object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"jwt_templates/{encode_path_param(template_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeletedObject,
                    parse_obj_as(
                        type_=DeletedObject,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def jwt_templates_update_template_by_id(
        self,
        template_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        claims: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        lifetime: typing.Optional[float] = OMIT,
        allowed_clock_skew: typing.Optional[float] = OMIT,
        custom_signing_key: typing.Optional[bool] = OMIT,
        signing_algorithm: typing.Optional[str] = OMIT,
        signing_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[JwtTemplate]:
        """
        Updates an existing JWT template

        Parameters
        ----------
        template_id : str
            The ID of the JWT template to update

        name : typing.Optional[str]
            JWT template name

        claims : typing.Optional[typing.Dict[str, typing.Any]]
            JWT template claims in JSON format

        lifetime : typing.Optional[float]
            JWT token lifetime

        allowed_clock_skew : typing.Optional[float]
            JWT token allowed clock skew

        custom_signing_key : typing.Optional[bool]
            Whether a custom signing key/algorithm is also provided for this template

        signing_algorithm : typing.Optional[str]
            The custom signing algorithm to use when minting JWTs

        signing_key : typing.Optional[str]
            The custom signing private key to use when minting JWTs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[JwtTemplate]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"jwt_templates/{encode_path_param(template_id)}",
            method="PATCH",
            json={
                "name": name,
                "claims": claims,
                "lifetime": lifetime,
                "allowed_clock_skew": allowed_clock_skew,
                "custom_signing_key": custom_signing_key,
                "signing_algorithm": signing_algorithm,
                "signing_key": signing_key,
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
                    JwtTemplate,
                    parse_obj_as(
                        type_=JwtTemplate,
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
