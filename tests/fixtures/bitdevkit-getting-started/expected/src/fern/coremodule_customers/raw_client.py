

import datetime as dt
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
from ..errors.conflict_error import ConflictError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.composite_specification import CompositeSpecification
from ..types.customer_address_model import CustomerAddressModel
from ..types.customer_model import CustomerModel
from ..types.filter_criteria import FilterCriteria
from ..types.filter_model import FilterModel
from ..types.filter_order_criteria import FilterOrderCriteria
from ..types.specification_node import SpecificationNode
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCoremoduleCustomersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def getbyid(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CustomerModel]:
        """
        Retrieves a single customer by their unique identifier. Returns 404 if the customer is not found.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomerModel]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/coremodule/customers/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomerModel,
                    parse_obj_as(
                        type_=CustomerModel,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def update(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        date_of_birth: typing.Optional[dt.date] = OMIT,
        email: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        concurrency_version: typing.Optional[str] = OMIT,
        addresses: typing.Optional[typing.Sequence[CustomerAddressModel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomerModel]:
        """
        Updates all details of an existing customer. Requires the customer ID in both the route and the request body. The concurrencyVersion must match to prevent conflicting updates (optimistic concurrency). Returns 409 Conflict if the version doesn't match.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]
            Gets or sets the unique identifier of the customer.

        first_name : typing.Optional[str]
            Gets or sets the customer's first name.

        last_name : typing.Optional[str]
            Gets or sets the customer's last name.

        number : typing.Optional[str]
            Gets or sets the customer number in format CUS-YYYY-NNNNNN (e.g., CUS-2024-100000).
            This is a system-generated sequential identifier unique per year.

        date_of_birth : typing.Optional[dt.date]
            Gets or sets the date of birth of the customer (optional).

        email : typing.Optional[str]
            Gets or sets the customer's email address.

        status : typing.Optional[str]
            Gets or sets the current status of the customer as a string value.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for valid values.

        concurrency_version : typing.Optional[str]
            Gets or sets the concurrency version token (as a string Guid).
            Used for optimistic concurrency control to prevent conflicting updates.
            Must be provided when updating to ensure the entity hasn't been modified by another operation.

        addresses : typing.Optional[typing.Sequence[CustomerAddressModel]]
            Gets or sets the collection of addresses associated with this customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomerModel]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/coremodule/customers/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "firstName": first_name,
                "lastName": last_name,
                "number": number,
                "dateOfBirth": date_of_birth,
                "email": email,
                "status": status,
                "concurrencyVersion": concurrency_version,
                "addresses": convert_and_respect_annotation_metadata(
                    object_=addresses,
                    annotation=typing.Optional[typing.Sequence[CustomerAddressModel]],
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
                    CustomerModel,
                    parse_obj_as(
                        type_=CustomerModel,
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
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Permanently deletes an existing customer identified by its unique identifier. This operation cannot be undone. Returns 204 No Content on success.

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
            f"api/coremodule/customers/{encode_path_param(id)}",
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def getall(
        self, *, filter: typing.Optional[FilterModel] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[CustomerModel]]:
        """
        Retrieves all customers matching the specified filter criteria. Supports pagination (page, pageSize), sorting (orderings), and filtering.

        Parameters
        ----------
        filter : typing.Optional[FilterModel]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CustomerModel]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/coremodule/customers",
            method="GET",
            params={
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=FilterModel, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomerModel],
                    parse_obj_as(
                        type_=typing.List[CustomerModel],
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def create(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        date_of_birth: typing.Optional[dt.date] = OMIT,
        email: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        concurrency_version: typing.Optional[str] = OMIT,
        addresses: typing.Optional[typing.Sequence[CustomerAddressModel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomerModel]:
        """
        Creates a new customer with the provided details. The customer number is automatically generated. Returns the created customer with a Location header pointing to the new resource.

        Parameters
        ----------
        id : typing.Optional[str]
            Gets or sets the unique identifier of the customer.

        first_name : typing.Optional[str]
            Gets or sets the customer's first name.

        last_name : typing.Optional[str]
            Gets or sets the customer's last name.

        number : typing.Optional[str]
            Gets or sets the customer number in format CUS-YYYY-NNNNNN (e.g., CUS-2024-100000).
            This is a system-generated sequential identifier unique per year.

        date_of_birth : typing.Optional[dt.date]
            Gets or sets the date of birth of the customer (optional).

        email : typing.Optional[str]
            Gets or sets the customer's email address.

        status : typing.Optional[str]
            Gets or sets the current status of the customer as a string value.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for valid values.

        concurrency_version : typing.Optional[str]
            Gets or sets the concurrency version token (as a string Guid).
            Used for optimistic concurrency control to prevent conflicting updates.
            Must be provided when updating to ensure the entity hasn't been modified by another operation.

        addresses : typing.Optional[typing.Sequence[CustomerAddressModel]]
            Gets or sets the collection of addresses associated with this customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomerModel]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/coremodule/customers",
            method="POST",
            json={
                "id": id,
                "firstName": first_name,
                "lastName": last_name,
                "number": number,
                "dateOfBirth": date_of_birth,
                "email": email,
                "status": status,
                "concurrencyVersion": concurrency_version,
                "addresses": convert_and_respect_annotation_metadata(
                    object_=addresses,
                    annotation=typing.Optional[typing.Sequence[CustomerAddressModel]],
                    direction="write",
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomerModel,
                    parse_obj_as(
                        type_=CustomerModel,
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def search(
        self,
        *,
        page: typing.Optional[int] = OMIT,
        page_size: typing.Optional[int] = OMIT,
        no_tracking: typing.Optional[bool] = OMIT,
        orderings: typing.Optional[typing.Sequence[FilterOrderCriteria]] = OMIT,
        filters: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        includes: typing.Optional[typing.Sequence[str]] = OMIT,
        hierarchy: typing.Optional[str] = OMIT,
        hierarchy_max_depth: typing.Optional[int] = OMIT,
        filter_criteria_schema: typing.Optional[FilterCriteria] = OMIT,
        composite_specification_schema: typing.Optional[CompositeSpecification] = OMIT,
        specification_node_schema: typing.Optional[SpecificationNode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CustomerModel]]:
        """
        Searches for customers matching the specified filter criteria provided in the request body. Use this endpoint for complex filter combinations that don't fit in query strings. Supports pagination, sorting, and filtering.

        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        no_tracking : typing.Optional[bool]

        orderings : typing.Optional[typing.Sequence[FilterOrderCriteria]]

        filters : typing.Optional[typing.Sequence[typing.Any]]

        includes : typing.Optional[typing.Sequence[str]]

        hierarchy : typing.Optional[str]

        hierarchy_max_depth : typing.Optional[int]

        filter_criteria_schema : typing.Optional[FilterCriteria]

        composite_specification_schema : typing.Optional[CompositeSpecification]

        specification_node_schema : typing.Optional[SpecificationNode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CustomerModel]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/coremodule/customers/search",
            method="POST",
            json={
                "page": page,
                "pageSize": page_size,
                "noTracking": no_tracking,
                "orderings": convert_and_respect_annotation_metadata(
                    object_=orderings,
                    annotation=typing.Optional[typing.Sequence[FilterOrderCriteria]],
                    direction="write",
                ),
                "filters": filters,
                "includes": includes,
                "hierarchy": hierarchy,
                "hierarchyMaxDepth": hierarchy_max_depth,
                "_FilterCriteriaSchema": filter_criteria_schema,
                "_CompositeSpecificationSchema": convert_and_respect_annotation_metadata(
                    object_=composite_specification_schema, annotation=CompositeSpecification, direction="write"
                ),
                "_SpecificationNodeSchema": specification_node_schema,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomerModel],
                    parse_obj_as(
                        type_=typing.List[CustomerModel],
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    def updatestatus(
        self, id: str, *, status: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CustomerModel]:
        """
        Updates only the status of an existing customer (e.g., Lead, Active, Retired). This is a partial update operation that modifies only the status field. Valid status values: "Lead", "Active", "Retired".

        Parameters
        ----------
        id : str

        status : typing.Optional[str]
            Gets or sets the new status value for the customer.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomerModel]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/coremodule/customers/{encode_path_param(id)}/status",
            method="PUT",
            json={
                "status": status,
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
                    CustomerModel,
                    parse_obj_as(
                        type_=CustomerModel,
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
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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


class AsyncRawCoremoduleCustomersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def getbyid(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CustomerModel]:
        """
        Retrieves a single customer by their unique identifier. Returns 404 if the customer is not found.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomerModel]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/coremodule/customers/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomerModel,
                    parse_obj_as(
                        type_=CustomerModel,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def update(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        date_of_birth: typing.Optional[dt.date] = OMIT,
        email: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        concurrency_version: typing.Optional[str] = OMIT,
        addresses: typing.Optional[typing.Sequence[CustomerAddressModel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomerModel]:
        """
        Updates all details of an existing customer. Requires the customer ID in both the route and the request body. The concurrencyVersion must match to prevent conflicting updates (optimistic concurrency). Returns 409 Conflict if the version doesn't match.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]
            Gets or sets the unique identifier of the customer.

        first_name : typing.Optional[str]
            Gets or sets the customer's first name.

        last_name : typing.Optional[str]
            Gets or sets the customer's last name.

        number : typing.Optional[str]
            Gets or sets the customer number in format CUS-YYYY-NNNNNN (e.g., CUS-2024-100000).
            This is a system-generated sequential identifier unique per year.

        date_of_birth : typing.Optional[dt.date]
            Gets or sets the date of birth of the customer (optional).

        email : typing.Optional[str]
            Gets or sets the customer's email address.

        status : typing.Optional[str]
            Gets or sets the current status of the customer as a string value.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for valid values.

        concurrency_version : typing.Optional[str]
            Gets or sets the concurrency version token (as a string Guid).
            Used for optimistic concurrency control to prevent conflicting updates.
            Must be provided when updating to ensure the entity hasn't been modified by another operation.

        addresses : typing.Optional[typing.Sequence[CustomerAddressModel]]
            Gets or sets the collection of addresses associated with this customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomerModel]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/coremodule/customers/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "firstName": first_name,
                "lastName": last_name,
                "number": number,
                "dateOfBirth": date_of_birth,
                "email": email,
                "status": status,
                "concurrencyVersion": concurrency_version,
                "addresses": convert_and_respect_annotation_metadata(
                    object_=addresses,
                    annotation=typing.Optional[typing.Sequence[CustomerAddressModel]],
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
                    CustomerModel,
                    parse_obj_as(
                        type_=CustomerModel,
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
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Permanently deletes an existing customer identified by its unique identifier. This operation cannot be undone. Returns 204 No Content on success.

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
            f"api/coremodule/customers/{encode_path_param(id)}",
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def getall(
        self, *, filter: typing.Optional[FilterModel] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[CustomerModel]]:
        """
        Retrieves all customers matching the specified filter criteria. Supports pagination (page, pageSize), sorting (orderings), and filtering.

        Parameters
        ----------
        filter : typing.Optional[FilterModel]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CustomerModel]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/coremodule/customers",
            method="GET",
            params={
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=FilterModel, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomerModel],
                    parse_obj_as(
                        type_=typing.List[CustomerModel],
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def create(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        date_of_birth: typing.Optional[dt.date] = OMIT,
        email: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        concurrency_version: typing.Optional[str] = OMIT,
        addresses: typing.Optional[typing.Sequence[CustomerAddressModel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomerModel]:
        """
        Creates a new customer with the provided details. The customer number is automatically generated. Returns the created customer with a Location header pointing to the new resource.

        Parameters
        ----------
        id : typing.Optional[str]
            Gets or sets the unique identifier of the customer.

        first_name : typing.Optional[str]
            Gets or sets the customer's first name.

        last_name : typing.Optional[str]
            Gets or sets the customer's last name.

        number : typing.Optional[str]
            Gets or sets the customer number in format CUS-YYYY-NNNNNN (e.g., CUS-2024-100000).
            This is a system-generated sequential identifier unique per year.

        date_of_birth : typing.Optional[dt.date]
            Gets or sets the date of birth of the customer (optional).

        email : typing.Optional[str]
            Gets or sets the customer's email address.

        status : typing.Optional[str]
            Gets or sets the current status of the customer as a string value.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for valid values.

        concurrency_version : typing.Optional[str]
            Gets or sets the concurrency version token (as a string Guid).
            Used for optimistic concurrency control to prevent conflicting updates.
            Must be provided when updating to ensure the entity hasn't been modified by another operation.

        addresses : typing.Optional[typing.Sequence[CustomerAddressModel]]
            Gets or sets the collection of addresses associated with this customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomerModel]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/coremodule/customers",
            method="POST",
            json={
                "id": id,
                "firstName": first_name,
                "lastName": last_name,
                "number": number,
                "dateOfBirth": date_of_birth,
                "email": email,
                "status": status,
                "concurrencyVersion": concurrency_version,
                "addresses": convert_and_respect_annotation_metadata(
                    object_=addresses,
                    annotation=typing.Optional[typing.Sequence[CustomerAddressModel]],
                    direction="write",
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomerModel,
                    parse_obj_as(
                        type_=CustomerModel,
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def search(
        self,
        *,
        page: typing.Optional[int] = OMIT,
        page_size: typing.Optional[int] = OMIT,
        no_tracking: typing.Optional[bool] = OMIT,
        orderings: typing.Optional[typing.Sequence[FilterOrderCriteria]] = OMIT,
        filters: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        includes: typing.Optional[typing.Sequence[str]] = OMIT,
        hierarchy: typing.Optional[str] = OMIT,
        hierarchy_max_depth: typing.Optional[int] = OMIT,
        filter_criteria_schema: typing.Optional[FilterCriteria] = OMIT,
        composite_specification_schema: typing.Optional[CompositeSpecification] = OMIT,
        specification_node_schema: typing.Optional[SpecificationNode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CustomerModel]]:
        """
        Searches for customers matching the specified filter criteria provided in the request body. Use this endpoint for complex filter combinations that don't fit in query strings. Supports pagination, sorting, and filtering.

        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        no_tracking : typing.Optional[bool]

        orderings : typing.Optional[typing.Sequence[FilterOrderCriteria]]

        filters : typing.Optional[typing.Sequence[typing.Any]]

        includes : typing.Optional[typing.Sequence[str]]

        hierarchy : typing.Optional[str]

        hierarchy_max_depth : typing.Optional[int]

        filter_criteria_schema : typing.Optional[FilterCriteria]

        composite_specification_schema : typing.Optional[CompositeSpecification]

        specification_node_schema : typing.Optional[SpecificationNode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CustomerModel]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/coremodule/customers/search",
            method="POST",
            json={
                "page": page,
                "pageSize": page_size,
                "noTracking": no_tracking,
                "orderings": convert_and_respect_annotation_metadata(
                    object_=orderings,
                    annotation=typing.Optional[typing.Sequence[FilterOrderCriteria]],
                    direction="write",
                ),
                "filters": filters,
                "includes": includes,
                "hierarchy": hierarchy,
                "hierarchyMaxDepth": hierarchy_max_depth,
                "_FilterCriteriaSchema": filter_criteria_schema,
                "_CompositeSpecificationSchema": convert_and_respect_annotation_metadata(
                    object_=composite_specification_schema, annotation=CompositeSpecification, direction="write"
                ),
                "_SpecificationNodeSchema": specification_node_schema,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomerModel],
                    parse_obj_as(
                        type_=typing.List[CustomerModel],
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def updatestatus(
        self, id: str, *, status: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CustomerModel]:
        """
        Updates only the status of an existing customer (e.g., Lead, Active, Retired). This is a partial update operation that modifies only the status field. Valid status values: "Lead", "Active", "Retired".

        Parameters
        ----------
        id : str

        status : typing.Optional[str]
            Gets or sets the new status value for the customer.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomerModel]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/coremodule/customers/{encode_path_param(id)}/status",
            method="PUT",
            json={
                "status": status,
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
                    CustomerModel,
                    parse_obj_as(
                        type_=CustomerModel,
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
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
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
