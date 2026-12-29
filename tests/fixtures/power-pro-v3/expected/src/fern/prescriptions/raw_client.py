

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
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.error_response import ErrorResponse
from ..types.load_strategy import LoadStrategy
from ..types.paginated_prescriptions import PaginatedPrescriptions
from ..types.prescription import Prescription
from ..types.resolve_batch_response import ResolveBatchResponse
from ..types.resolved_prescription import ResolvedPrescription
from ..types.set_scheme import SetScheme
from .types.delete_prescriptions_id_request_x_admin import DeletePrescriptionsIdRequestXAdmin
from .types.get_prescriptions_request_sort_by import GetPrescriptionsRequestSortBy
from .types.get_prescriptions_request_sort_order import GetPrescriptionsRequestSortOrder
from .types.post_prescriptions_request_x_admin import PostPrescriptionsRequestXAdmin
from .types.put_prescriptions_id_request_x_admin import PutPrescriptionsIdRequestXAdmin
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPrescriptionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_all_prescriptions(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetPrescriptionsRequestSortBy] = None,
        sort_order: typing.Optional[GetPrescriptionsRequestSortOrder] = None,
        lift_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPrescriptions]:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetPrescriptionsRequestSortBy]

        sort_order : typing.Optional[GetPrescriptionsRequestSortOrder]

        lift_id : typing.Optional[str]
            Filter by lift ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedPrescriptions]
            Paginated list of prescriptions
        """
        _response = self._client_wrapper.httpx_client.request(
            "prescriptions",
            method="GET",
            params={
                "page": page,
                "pageSize": page_size,
                "sortBy": sort_by,
                "sortOrder": sort_order,
                "lift_id": lift_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedPrescriptions,
                    parse_obj_as(
                        type_=PaginatedPrescriptions,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def create_a_prescription(
        self,
        *,
        lift_id: str,
        load_strategy: LoadStrategy,
        set_scheme: SetScheme,
        admin: typing.Optional[PostPrescriptionsRequestXAdmin] = None,
        order: typing.Optional[int] = OMIT,
        notes: typing.Optional[str] = OMIT,
        rest_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Prescription]:
        """
        Create a new prescription (admin only)

        Parameters
        ----------
        lift_id : str

        load_strategy : LoadStrategy

        set_scheme : SetScheme

        admin : typing.Optional[PostPrescriptionsRequestXAdmin]
            Set to "true" for admin privileges

        order : typing.Optional[int]

        notes : typing.Optional[str]

        rest_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Prescription]
            Prescription created
        """
        _response = self._client_wrapper.httpx_client.request(
            "prescriptions",
            method="POST",
            json={
                "liftId": lift_id,
                "loadStrategy": convert_and_respect_annotation_metadata(
                    object_=load_strategy, annotation=LoadStrategy, direction="write"
                ),
                "setScheme": convert_and_respect_annotation_metadata(
                    object_=set_scheme, annotation=SetScheme, direction="write"
                ),
                "order": order,
                "notes": notes,
                "restSeconds": rest_seconds,
            },
            headers={
                "content-type": "application/json",
                "X-Admin": admin.value if admin is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Prescription,
                    parse_obj_as(
                        type_=Prescription,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def get_a_prescription_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Prescription]:
        """
        Parameters
        ----------
        id : str
            Prescription ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Prescription]
            Prescription found
        """
        _response = self._client_wrapper.httpx_client.request(
            f"prescriptions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Prescription,
                    parse_obj_as(
                        type_=Prescription,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def update_a_prescription(
        self,
        id: str,
        *,
        admin: typing.Optional[PutPrescriptionsIdRequestXAdmin] = None,
        lift_id: typing.Optional[str] = OMIT,
        load_strategy: typing.Optional[LoadStrategy] = OMIT,
        set_scheme: typing.Optional[SetScheme] = OMIT,
        order: typing.Optional[int] = OMIT,
        notes: typing.Optional[str] = OMIT,
        rest_seconds: typing.Optional[int] = OMIT,
        clear_rest_seconds: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Prescription]:
        """
        Update a prescription (admin only)

        Parameters
        ----------
        id : str
            Prescription ID

        admin : typing.Optional[PutPrescriptionsIdRequestXAdmin]
            Set to "true" for admin privileges

        lift_id : typing.Optional[str]

        load_strategy : typing.Optional[LoadStrategy]

        set_scheme : typing.Optional[SetScheme]

        order : typing.Optional[int]

        notes : typing.Optional[str]

        rest_seconds : typing.Optional[int]

        clear_rest_seconds : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Prescription]
            Prescription updated
        """
        _response = self._client_wrapper.httpx_client.request(
            f"prescriptions/{encode_path_param(id)}",
            method="PUT",
            json={
                "liftId": lift_id,
                "loadStrategy": convert_and_respect_annotation_metadata(
                    object_=load_strategy, annotation=LoadStrategy, direction="write"
                ),
                "setScheme": convert_and_respect_annotation_metadata(
                    object_=set_scheme, annotation=SetScheme, direction="write"
                ),
                "order": order,
                "notes": notes,
                "restSeconds": rest_seconds,
                "clearRestSeconds": clear_rest_seconds,
            },
            headers={
                "content-type": "application/json",
                "X-Admin": admin.value if admin is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Prescription,
                    parse_obj_as(
                        type_=Prescription,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def delete_a_prescription(
        self,
        id: str,
        *,
        admin: typing.Optional[DeletePrescriptionsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Delete a prescription (admin only)

        Parameters
        ----------
        id : str
            Prescription ID

        admin : typing.Optional[DeletePrescriptionsIdRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"prescriptions/{encode_path_param(id)}",
            method="DELETE",
            headers={
                "X-Admin": admin.value if admin is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def resolve_a_prescription(
        self, id: str, *, user_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResolvedPrescription]:
        """
        Resolve a prescription to concrete sets/reps/weights for a user

        Parameters
        ----------
        id : str
            Prescription ID

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResolvedPrescription]
            Resolved prescription
        """
        _response = self._client_wrapper.httpx_client.request(
            f"prescriptions/{encode_path_param(id)}/resolve",
            method="POST",
            json={
                "userId": user_id,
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
                    ResolvedPrescription,
                    parse_obj_as(
                        type_=ResolvedPrescription,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def resolve_multiple_prescriptions(
        self,
        *,
        prescription_ids: typing.Sequence[str],
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ResolveBatchResponse]:
        """
        Resolve multiple prescriptions at once

        Parameters
        ----------
        prescription_ids : typing.Sequence[str]

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResolveBatchResponse]
            Batch resolution results
        """
        _response = self._client_wrapper.httpx_client.request(
            "prescriptions/resolve-batch",
            method="POST",
            json={
                "prescriptionIds": prescription_ids,
                "userId": user_id,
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
                    ResolveBatchResponse,
                    parse_obj_as(
                        type_=ResolveBatchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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


class AsyncRawPrescriptionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_all_prescriptions(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetPrescriptionsRequestSortBy] = None,
        sort_order: typing.Optional[GetPrescriptionsRequestSortOrder] = None,
        lift_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedPrescriptions]:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetPrescriptionsRequestSortBy]

        sort_order : typing.Optional[GetPrescriptionsRequestSortOrder]

        lift_id : typing.Optional[str]
            Filter by lift ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedPrescriptions]
            Paginated list of prescriptions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "prescriptions",
            method="GET",
            params={
                "page": page,
                "pageSize": page_size,
                "sortBy": sort_by,
                "sortOrder": sort_order,
                "lift_id": lift_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedPrescriptions,
                    parse_obj_as(
                        type_=PaginatedPrescriptions,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def create_a_prescription(
        self,
        *,
        lift_id: str,
        load_strategy: LoadStrategy,
        set_scheme: SetScheme,
        admin: typing.Optional[PostPrescriptionsRequestXAdmin] = None,
        order: typing.Optional[int] = OMIT,
        notes: typing.Optional[str] = OMIT,
        rest_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Prescription]:
        """
        Create a new prescription (admin only)

        Parameters
        ----------
        lift_id : str

        load_strategy : LoadStrategy

        set_scheme : SetScheme

        admin : typing.Optional[PostPrescriptionsRequestXAdmin]
            Set to "true" for admin privileges

        order : typing.Optional[int]

        notes : typing.Optional[str]

        rest_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Prescription]
            Prescription created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "prescriptions",
            method="POST",
            json={
                "liftId": lift_id,
                "loadStrategy": convert_and_respect_annotation_metadata(
                    object_=load_strategy, annotation=LoadStrategy, direction="write"
                ),
                "setScheme": convert_and_respect_annotation_metadata(
                    object_=set_scheme, annotation=SetScheme, direction="write"
                ),
                "order": order,
                "notes": notes,
                "restSeconds": rest_seconds,
            },
            headers={
                "content-type": "application/json",
                "X-Admin": admin.value if admin is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Prescription,
                    parse_obj_as(
                        type_=Prescription,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def get_a_prescription_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Prescription]:
        """
        Parameters
        ----------
        id : str
            Prescription ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Prescription]
            Prescription found
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"prescriptions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Prescription,
                    parse_obj_as(
                        type_=Prescription,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def update_a_prescription(
        self,
        id: str,
        *,
        admin: typing.Optional[PutPrescriptionsIdRequestXAdmin] = None,
        lift_id: typing.Optional[str] = OMIT,
        load_strategy: typing.Optional[LoadStrategy] = OMIT,
        set_scheme: typing.Optional[SetScheme] = OMIT,
        order: typing.Optional[int] = OMIT,
        notes: typing.Optional[str] = OMIT,
        rest_seconds: typing.Optional[int] = OMIT,
        clear_rest_seconds: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Prescription]:
        """
        Update a prescription (admin only)

        Parameters
        ----------
        id : str
            Prescription ID

        admin : typing.Optional[PutPrescriptionsIdRequestXAdmin]
            Set to "true" for admin privileges

        lift_id : typing.Optional[str]

        load_strategy : typing.Optional[LoadStrategy]

        set_scheme : typing.Optional[SetScheme]

        order : typing.Optional[int]

        notes : typing.Optional[str]

        rest_seconds : typing.Optional[int]

        clear_rest_seconds : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Prescription]
            Prescription updated
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"prescriptions/{encode_path_param(id)}",
            method="PUT",
            json={
                "liftId": lift_id,
                "loadStrategy": convert_and_respect_annotation_metadata(
                    object_=load_strategy, annotation=LoadStrategy, direction="write"
                ),
                "setScheme": convert_and_respect_annotation_metadata(
                    object_=set_scheme, annotation=SetScheme, direction="write"
                ),
                "order": order,
                "notes": notes,
                "restSeconds": rest_seconds,
                "clearRestSeconds": clear_rest_seconds,
            },
            headers={
                "content-type": "application/json",
                "X-Admin": admin.value if admin is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Prescription,
                    parse_obj_as(
                        type_=Prescription,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def delete_a_prescription(
        self,
        id: str,
        *,
        admin: typing.Optional[DeletePrescriptionsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Delete a prescription (admin only)

        Parameters
        ----------
        id : str
            Prescription ID

        admin : typing.Optional[DeletePrescriptionsIdRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"prescriptions/{encode_path_param(id)}",
            method="DELETE",
            headers={
                "X-Admin": admin.value if admin is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def resolve_a_prescription(
        self, id: str, *, user_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResolvedPrescription]:
        """
        Resolve a prescription to concrete sets/reps/weights for a user

        Parameters
        ----------
        id : str
            Prescription ID

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResolvedPrescription]
            Resolved prescription
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"prescriptions/{encode_path_param(id)}/resolve",
            method="POST",
            json={
                "userId": user_id,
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
                    ResolvedPrescription,
                    parse_obj_as(
                        type_=ResolvedPrescription,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def resolve_multiple_prescriptions(
        self,
        *,
        prescription_ids: typing.Sequence[str],
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ResolveBatchResponse]:
        """
        Resolve multiple prescriptions at once

        Parameters
        ----------
        prescription_ids : typing.Sequence[str]

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResolveBatchResponse]
            Batch resolution results
        """
        _response = await self._client_wrapper.httpx_client.request(
            "prescriptions/resolve-batch",
            method="POST",
            json={
                "prescriptionIds": prescription_ids,
                "userId": user_id,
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
                    ResolveBatchResponse,
                    parse_obj_as(
                        type_=ResolveBatchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
