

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
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.clerk_errors import ClerkErrors
from ..types.deleted_object import DeletedObject
from ..types.saml_connection import SamlConnection
from ..types.saml_connections import SamlConnections
from .types.saml_connections_beta_create_new_connection_request_attribute_mapping import (
    SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping,
)
from .types.saml_connections_beta_create_new_connection_request_provider import (
    SamlConnectionsBetaCreateNewConnectionRequestProvider,
)
from .types.saml_connections_beta_update_connection_by_id_request_attribute_mapping import (
    SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSamlConnectionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def saml_connections_beta_get_list(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SamlConnections]:
        """
        Returns the list of SAML Connections for an instance.
        Results can be paginated using the optional `limit` and `offset` query parameters.
        The SAML Connections are ordered by descending creation date and the most recent will be returned first.

        Parameters
        ----------
        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SamlConnections]
            A list of SAML Connections
        """
        _response = self._client_wrapper.httpx_client.request(
            "saml_connections",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SamlConnections,
                    parse_obj_as(
                        type_=SamlConnections,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def saml_connections_beta_create_new_connection(
        self,
        *,
        name: str,
        domain: str,
        provider: SamlConnectionsBetaCreateNewConnectionRequestProvider,
        idp_entity_id: typing.Optional[str] = OMIT,
        idp_sso_url: typing.Optional[str] = OMIT,
        idp_certificate: typing.Optional[str] = OMIT,
        idp_metadata_url: typing.Optional[str] = OMIT,
        idp_metadata: typing.Optional[str] = OMIT,
        attribute_mapping: typing.Optional[SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SamlConnection]:
        """
        Create a new SAML Connection.

        Parameters
        ----------
        name : str
            The name to use as a label for this SAML Connection

        domain : str
            The domain of your organization. Sign in flows using an email with this domain, will use this SAML Connection.

        provider : SamlConnectionsBetaCreateNewConnectionRequestProvider
            The IdP provider of the connection.

        idp_entity_id : typing.Optional[str]
            The Entity ID as provided by the IdP

        idp_sso_url : typing.Optional[str]
            The Single-Sign On URL as provided by the IdP

        idp_certificate : typing.Optional[str]
            The X.509 certificate as provided by the IdP

        idp_metadata_url : typing.Optional[str]
            The URL which serves the IdP metadata. If present, it takes priority over the corresponding individual properties

        idp_metadata : typing.Optional[str]
            The XML content of the IdP metadata file. If present, it takes priority over the corresponding individual properties

        attribute_mapping : typing.Optional[SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping]
            Define the attribute name mapping between Identity Provider and Clerk's user properties

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SamlConnection]
            A SAML Connection
        """
        _response = self._client_wrapper.httpx_client.request(
            "saml_connections",
            method="POST",
            json={
                "name": name,
                "domain": domain,
                "provider": provider,
                "idp_entity_id": idp_entity_id,
                "idp_sso_url": idp_sso_url,
                "idp_certificate": idp_certificate,
                "idp_metadata_url": idp_metadata_url,
                "idp_metadata": idp_metadata,
                "attribute_mapping": convert_and_respect_annotation_metadata(
                    object_=attribute_mapping,
                    annotation=typing.Optional[SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping],
                    direction="write",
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
                    SamlConnection,
                    parse_obj_as(
                        type_=SamlConnection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def saml_connections_beta_get_by_id(
        self, saml_connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SamlConnection]:
        """
        Fetches the SAML Connection whose ID matches the provided `saml_connection_id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SamlConnection]
            A SAML Connection
        """
        _response = self._client_wrapper.httpx_client.request(
            f"saml_connections/{encode_path_param(saml_connection_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SamlConnection,
                    parse_obj_as(
                        type_=SamlConnection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def saml_connections_beta_delete_connection_by_id(
        self, saml_connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeletedObject]:
        """
        Deletes the SAML Connection whose ID matches the provided `id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeletedObject]
            Deleted Object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"saml_connections/{encode_path_param(saml_connection_id)}",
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

    def saml_connections_beta_update_connection_by_id(
        self,
        saml_connection_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        domain: typing.Optional[str] = OMIT,
        idp_entity_id: typing.Optional[str] = OMIT,
        idp_sso_url: typing.Optional[str] = OMIT,
        idp_certificate: typing.Optional[str] = OMIT,
        idp_metadata_url: typing.Optional[str] = OMIT,
        idp_metadata: typing.Optional[str] = OMIT,
        attribute_mapping: typing.Optional[SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping] = OMIT,
        active: typing.Optional[bool] = OMIT,
        sync_user_attributes: typing.Optional[bool] = OMIT,
        allow_subdomains: typing.Optional[bool] = OMIT,
        allow_idp_initiated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SamlConnection]:
        """
        Updates the SAML Connection whose ID matches the provided `id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection to update

        name : typing.Optional[str]
            The name of the new SAML Connection

        domain : typing.Optional[str]
            The domain to use for the new SAML Connection

        idp_entity_id : typing.Optional[str]
            The entity id as provided by the IdP

        idp_sso_url : typing.Optional[str]
            The SSO url as provided by the IdP

        idp_certificate : typing.Optional[str]
            The x509 certificated as provided by the IdP

        idp_metadata_url : typing.Optional[str]
            The URL which serves the IdP metadata. If present, it takes priority over the corresponding individual properties and replaces them

        idp_metadata : typing.Optional[str]
            The XML content of the IdP metadata file. If present, it takes priority over the corresponding individual properties

        attribute_mapping : typing.Optional[SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping]
            Define the atrtibute name mapping between Identity Provider and Clerk's user properties

        active : typing.Optional[bool]
            Activate or de-activate the SAML Connection

        sync_user_attributes : typing.Optional[bool]
            Controls whether to update the user's attributes in each sign-in

        allow_subdomains : typing.Optional[bool]
            Allow users with an email address subdomain to use this connection in order to authenticate

        allow_idp_initiated : typing.Optional[bool]
            Enable or deactivate IdP-initiated flows

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SamlConnection]
            A SAML Connection
        """
        _response = self._client_wrapper.httpx_client.request(
            f"saml_connections/{encode_path_param(saml_connection_id)}",
            method="PATCH",
            json={
                "name": name,
                "domain": domain,
                "idp_entity_id": idp_entity_id,
                "idp_sso_url": idp_sso_url,
                "idp_certificate": idp_certificate,
                "idp_metadata_url": idp_metadata_url,
                "idp_metadata": idp_metadata,
                "attribute_mapping": convert_and_respect_annotation_metadata(
                    object_=attribute_mapping,
                    annotation=typing.Optional[SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping],
                    direction="write",
                ),
                "active": active,
                "sync_user_attributes": sync_user_attributes,
                "allow_subdomains": allow_subdomains,
                "allow_idp_initiated": allow_idp_initiated,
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
                    SamlConnection,
                    parse_obj_as(
                        type_=SamlConnection,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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


class AsyncRawSamlConnectionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def saml_connections_beta_get_list(
        self,
        *,
        limit: typing.Optional[float] = None,
        offset: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SamlConnections]:
        """
        Returns the list of SAML Connections for an instance.
        Results can be paginated using the optional `limit` and `offset` query parameters.
        The SAML Connections are ordered by descending creation date and the most recent will be returned first.

        Parameters
        ----------
        limit : typing.Optional[float]
            Applies a limit to the number of results returned.
            Can be used for paginating the results together with `offset`.
            Must be an integer greater than zero and less than 500.
            By default, if not supplied, a limit of 10 is used.

        offset : typing.Optional[float]
            Skip the first `offset` results when paginating.
            Needs to be an integer greater or equal to zero.
            To be used in conjunction with `limit`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SamlConnections]
            A list of SAML Connections
        """
        _response = await self._client_wrapper.httpx_client.request(
            "saml_connections",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SamlConnections,
                    parse_obj_as(
                        type_=SamlConnections,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def saml_connections_beta_create_new_connection(
        self,
        *,
        name: str,
        domain: str,
        provider: SamlConnectionsBetaCreateNewConnectionRequestProvider,
        idp_entity_id: typing.Optional[str] = OMIT,
        idp_sso_url: typing.Optional[str] = OMIT,
        idp_certificate: typing.Optional[str] = OMIT,
        idp_metadata_url: typing.Optional[str] = OMIT,
        idp_metadata: typing.Optional[str] = OMIT,
        attribute_mapping: typing.Optional[SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SamlConnection]:
        """
        Create a new SAML Connection.

        Parameters
        ----------
        name : str
            The name to use as a label for this SAML Connection

        domain : str
            The domain of your organization. Sign in flows using an email with this domain, will use this SAML Connection.

        provider : SamlConnectionsBetaCreateNewConnectionRequestProvider
            The IdP provider of the connection.

        idp_entity_id : typing.Optional[str]
            The Entity ID as provided by the IdP

        idp_sso_url : typing.Optional[str]
            The Single-Sign On URL as provided by the IdP

        idp_certificate : typing.Optional[str]
            The X.509 certificate as provided by the IdP

        idp_metadata_url : typing.Optional[str]
            The URL which serves the IdP metadata. If present, it takes priority over the corresponding individual properties

        idp_metadata : typing.Optional[str]
            The XML content of the IdP metadata file. If present, it takes priority over the corresponding individual properties

        attribute_mapping : typing.Optional[SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping]
            Define the attribute name mapping between Identity Provider and Clerk's user properties

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SamlConnection]
            A SAML Connection
        """
        _response = await self._client_wrapper.httpx_client.request(
            "saml_connections",
            method="POST",
            json={
                "name": name,
                "domain": domain,
                "provider": provider,
                "idp_entity_id": idp_entity_id,
                "idp_sso_url": idp_sso_url,
                "idp_certificate": idp_certificate,
                "idp_metadata_url": idp_metadata_url,
                "idp_metadata": idp_metadata,
                "attribute_mapping": convert_and_respect_annotation_metadata(
                    object_=attribute_mapping,
                    annotation=typing.Optional[SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping],
                    direction="write",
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
                    SamlConnection,
                    parse_obj_as(
                        type_=SamlConnection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def saml_connections_beta_get_by_id(
        self, saml_connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SamlConnection]:
        """
        Fetches the SAML Connection whose ID matches the provided `saml_connection_id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SamlConnection]
            A SAML Connection
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"saml_connections/{encode_path_param(saml_connection_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SamlConnection,
                    parse_obj_as(
                        type_=SamlConnection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def saml_connections_beta_delete_connection_by_id(
        self, saml_connection_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeletedObject]:
        """
        Deletes the SAML Connection whose ID matches the provided `id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeletedObject]
            Deleted Object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"saml_connections/{encode_path_param(saml_connection_id)}",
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

    async def saml_connections_beta_update_connection_by_id(
        self,
        saml_connection_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        domain: typing.Optional[str] = OMIT,
        idp_entity_id: typing.Optional[str] = OMIT,
        idp_sso_url: typing.Optional[str] = OMIT,
        idp_certificate: typing.Optional[str] = OMIT,
        idp_metadata_url: typing.Optional[str] = OMIT,
        idp_metadata: typing.Optional[str] = OMIT,
        attribute_mapping: typing.Optional[SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping] = OMIT,
        active: typing.Optional[bool] = OMIT,
        sync_user_attributes: typing.Optional[bool] = OMIT,
        allow_subdomains: typing.Optional[bool] = OMIT,
        allow_idp_initiated: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SamlConnection]:
        """
        Updates the SAML Connection whose ID matches the provided `id` in the path.

        Parameters
        ----------
        saml_connection_id : str
            The ID of the SAML Connection to update

        name : typing.Optional[str]
            The name of the new SAML Connection

        domain : typing.Optional[str]
            The domain to use for the new SAML Connection

        idp_entity_id : typing.Optional[str]
            The entity id as provided by the IdP

        idp_sso_url : typing.Optional[str]
            The SSO url as provided by the IdP

        idp_certificate : typing.Optional[str]
            The x509 certificated as provided by the IdP

        idp_metadata_url : typing.Optional[str]
            The URL which serves the IdP metadata. If present, it takes priority over the corresponding individual properties and replaces them

        idp_metadata : typing.Optional[str]
            The XML content of the IdP metadata file. If present, it takes priority over the corresponding individual properties

        attribute_mapping : typing.Optional[SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping]
            Define the atrtibute name mapping between Identity Provider and Clerk's user properties

        active : typing.Optional[bool]
            Activate or de-activate the SAML Connection

        sync_user_attributes : typing.Optional[bool]
            Controls whether to update the user's attributes in each sign-in

        allow_subdomains : typing.Optional[bool]
            Allow users with an email address subdomain to use this connection in order to authenticate

        allow_idp_initiated : typing.Optional[bool]
            Enable or deactivate IdP-initiated flows

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SamlConnection]
            A SAML Connection
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"saml_connections/{encode_path_param(saml_connection_id)}",
            method="PATCH",
            json={
                "name": name,
                "domain": domain,
                "idp_entity_id": idp_entity_id,
                "idp_sso_url": idp_sso_url,
                "idp_certificate": idp_certificate,
                "idp_metadata_url": idp_metadata_url,
                "idp_metadata": idp_metadata,
                "attribute_mapping": convert_and_respect_annotation_metadata(
                    object_=attribute_mapping,
                    annotation=typing.Optional[SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping],
                    direction="write",
                ),
                "active": active,
                "sync_user_attributes": sync_user_attributes,
                "allow_subdomains": allow_subdomains,
                "allow_idp_initiated": allow_idp_initiated,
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
                    SamlConnection,
                    parse_obj_as(
                        type_=SamlConnection,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
