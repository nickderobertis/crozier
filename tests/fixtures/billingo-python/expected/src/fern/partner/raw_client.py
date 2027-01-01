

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
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.address import Address
from ..types.client_error_response import ClientErrorResponse
from ..types.partner import Partner
from ..types.partner_custom_billing_settings import PartnerCustomBillingSettings
from ..types.partner_list import PartnerList
from ..types.partner_tax_type import PartnerTaxType
from ..types.server_error_response import ServerErrorResponse
from ..types.subscription_error_response import SubscriptionErrorResponse
from ..types.too_many_requests_response import TooManyRequestsResponse
from ..types.validation_error_response import ValidationErrorResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPartnerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_partner(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PartnerList]:
        """
        Returns a list of your partners. The partners are returned sorted by creation date, with the most recent partners appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        query : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PartnerList]
            Success response
        """
        _response = self._client_wrapper.httpx_client.request(
            "partners",
            method="GET",
            params={
                "page": page,
                "per_page": per_page,
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PartnerList,
                    parse_obj_as(
                        type_=PartnerList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    def create_partner(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[Address] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        taxcode: typing.Optional[str] = OMIT,
        iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        account_number: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        tax_type: typing.Optional[PartnerTaxType] = OMIT,
        custom_billing_settings: typing.Optional[PartnerCustomBillingSettings] = OMIT,
        group_member_tax_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Partner]:
        """
        Create a new partner. Returns a partner object if the create is succeded.

        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        address : typing.Optional[Address]

        emails : typing.Optional[typing.Sequence[str]]

        taxcode : typing.Optional[str]

        iban : typing.Optional[str]

        swift : typing.Optional[str]

        account_number : typing.Optional[str]

        phone : typing.Optional[str]

        general_ledger_number : typing.Optional[str]

        tax_type : typing.Optional[PartnerTaxType]

        custom_billing_settings : typing.Optional[PartnerCustomBillingSettings]

        group_member_tax_number : typing.Optional[str]
            The tax number of group member. Send tax number for update. Send empty string for delete. Ignored if omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Partner]
            Partner created successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "partners",
            method="POST",
            json={
                "id": id,
                "name": name,
                "address": convert_and_respect_annotation_metadata(
                    object_=address, annotation=Address, direction="write"
                ),
                "emails": emails,
                "taxcode": taxcode,
                "iban": iban,
                "swift": swift,
                "account_number": account_number,
                "phone": phone,
                "general_ledger_number": general_ledger_number,
                "tax_type": tax_type,
                "custom_billing_settings": convert_and_respect_annotation_metadata(
                    object_=custom_billing_settings, annotation=PartnerCustomBillingSettings, direction="write"
                ),
                "group_member_tax_number": group_member_tax_number,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Partner,
                    parse_obj_as(
                        type_=Partner,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    def get_partner(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Partner]:
        """
        Retrieves the details of an existing partner.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Partner]
            Success response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"partners/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Partner,
                    parse_obj_as(
                        type_=Partner,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    def update_partner(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[Address] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        taxcode: typing.Optional[str] = OMIT,
        iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        account_number: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        tax_type: typing.Optional[PartnerTaxType] = OMIT,
        custom_billing_settings: typing.Optional[PartnerCustomBillingSettings] = OMIT,
        group_member_tax_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Partner]:
        """
        Update an existing partner. Returns a partner object if the update is succeded.

        Parameters
        ----------
        id_ : int

        id : typing.Optional[int]

        name : typing.Optional[str]

        address : typing.Optional[Address]

        emails : typing.Optional[typing.Sequence[str]]

        taxcode : typing.Optional[str]

        iban : typing.Optional[str]

        swift : typing.Optional[str]

        account_number : typing.Optional[str]

        phone : typing.Optional[str]

        general_ledger_number : typing.Optional[str]

        tax_type : typing.Optional[PartnerTaxType]

        custom_billing_settings : typing.Optional[PartnerCustomBillingSettings]

        group_member_tax_number : typing.Optional[str]
            The tax number of group member. Send tax number for update. Send empty string for delete. Ignored if omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Partner]
            Partner updated successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"partners/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "address": convert_and_respect_annotation_metadata(
                    object_=address, annotation=Address, direction="write"
                ),
                "emails": emails,
                "taxcode": taxcode,
                "iban": iban,
                "swift": swift,
                "account_number": account_number,
                "phone": phone,
                "general_ledger_number": general_ledger_number,
                "tax_type": tax_type,
                "custom_billing_settings": convert_and_respect_annotation_metadata(
                    object_=custom_billing_settings, annotation=PartnerCustomBillingSettings, direction="write"
                ),
                "group_member_tax_number": group_member_tax_number,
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
                    Partner,
                    parse_obj_as(
                        type_=Partner,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    def delete_partner(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete an existing partner.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"partners/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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


class AsyncRawPartnerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_partner(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PartnerList]:
        """
        Returns a list of your partners. The partners are returned sorted by creation date, with the most recent partners appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        query : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PartnerList]
            Success response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "partners",
            method="GET",
            params={
                "page": page,
                "per_page": per_page,
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PartnerList,
                    parse_obj_as(
                        type_=PartnerList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    async def create_partner(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[Address] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        taxcode: typing.Optional[str] = OMIT,
        iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        account_number: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        tax_type: typing.Optional[PartnerTaxType] = OMIT,
        custom_billing_settings: typing.Optional[PartnerCustomBillingSettings] = OMIT,
        group_member_tax_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Partner]:
        """
        Create a new partner. Returns a partner object if the create is succeded.

        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        address : typing.Optional[Address]

        emails : typing.Optional[typing.Sequence[str]]

        taxcode : typing.Optional[str]

        iban : typing.Optional[str]

        swift : typing.Optional[str]

        account_number : typing.Optional[str]

        phone : typing.Optional[str]

        general_ledger_number : typing.Optional[str]

        tax_type : typing.Optional[PartnerTaxType]

        custom_billing_settings : typing.Optional[PartnerCustomBillingSettings]

        group_member_tax_number : typing.Optional[str]
            The tax number of group member. Send tax number for update. Send empty string for delete. Ignored if omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Partner]
            Partner created successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "partners",
            method="POST",
            json={
                "id": id,
                "name": name,
                "address": convert_and_respect_annotation_metadata(
                    object_=address, annotation=Address, direction="write"
                ),
                "emails": emails,
                "taxcode": taxcode,
                "iban": iban,
                "swift": swift,
                "account_number": account_number,
                "phone": phone,
                "general_ledger_number": general_ledger_number,
                "tax_type": tax_type,
                "custom_billing_settings": convert_and_respect_annotation_metadata(
                    object_=custom_billing_settings, annotation=PartnerCustomBillingSettings, direction="write"
                ),
                "group_member_tax_number": group_member_tax_number,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Partner,
                    parse_obj_as(
                        type_=Partner,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    async def get_partner(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Partner]:
        """
        Retrieves the details of an existing partner.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Partner]
            Success response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"partners/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Partner,
                    parse_obj_as(
                        type_=Partner,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    async def update_partner(
        self,
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        address: typing.Optional[Address] = OMIT,
        emails: typing.Optional[typing.Sequence[str]] = OMIT,
        taxcode: typing.Optional[str] = OMIT,
        iban: typing.Optional[str] = OMIT,
        swift: typing.Optional[str] = OMIT,
        account_number: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        tax_type: typing.Optional[PartnerTaxType] = OMIT,
        custom_billing_settings: typing.Optional[PartnerCustomBillingSettings] = OMIT,
        group_member_tax_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Partner]:
        """
        Update an existing partner. Returns a partner object if the update is succeded.

        Parameters
        ----------
        id_ : int

        id : typing.Optional[int]

        name : typing.Optional[str]

        address : typing.Optional[Address]

        emails : typing.Optional[typing.Sequence[str]]

        taxcode : typing.Optional[str]

        iban : typing.Optional[str]

        swift : typing.Optional[str]

        account_number : typing.Optional[str]

        phone : typing.Optional[str]

        general_ledger_number : typing.Optional[str]

        tax_type : typing.Optional[PartnerTaxType]

        custom_billing_settings : typing.Optional[PartnerCustomBillingSettings]

        group_member_tax_number : typing.Optional[str]
            The tax number of group member. Send tax number for update. Send empty string for delete. Ignored if omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Partner]
            Partner updated successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"partners/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "address": convert_and_respect_annotation_metadata(
                    object_=address, annotation=Address, direction="write"
                ),
                "emails": emails,
                "taxcode": taxcode,
                "iban": iban,
                "swift": swift,
                "account_number": account_number,
                "phone": phone,
                "general_ledger_number": general_ledger_number,
                "tax_type": tax_type,
                "custom_billing_settings": convert_and_respect_annotation_metadata(
                    object_=custom_billing_settings, annotation=PartnerCustomBillingSettings, direction="write"
                ),
                "group_member_tax_number": group_member_tax_number,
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
                    Partner,
                    parse_obj_as(
                        type_=Partner,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    async def delete_partner(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an existing partner.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"partners/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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
