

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
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.contact_channel import ContactChannel
from ..types.problem import Problem
from ..types.stakeholder import Stakeholder
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawErrandStakeholdersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_stakeholders(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Stakeholder]]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Stakeholder]]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/stakeholders",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Stakeholder],
                    parse_obj_as(
                        type_=typing.List[Stakeholder],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def create_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        external_id_type: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        organization_name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        care_of: typing.Optional[str] = OMIT,
        zip_code: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Creates a new stakeholder on the errand

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        id : typing.Optional[str]
            Unique identifier

        external_id : typing.Optional[str]
            External id for the stakeholder

        external_id_type : typing.Optional[str]
            Type of external id

        role : typing.Optional[str]
            Role of the stakeholder on the errand

        first_name : typing.Optional[str]
            First name

        last_name : typing.Optional[str]
            Last name

        organization_name : typing.Optional[str]
            Organization name

        address : typing.Optional[str]
            Address

        care_of : typing.Optional[str]
            Care of

        zip_code : typing.Optional[str]
            Zip code

        city : typing.Optional[str]
            City

        country : typing.Optional[str]
            Country

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            Contact channels for the stakeholder

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/stakeholders",
            method="POST",
            json={
                "id": id,
                "externalId": external_id,
                "externalIdType": external_id_type,
                "role": role,
                "firstName": first_name,
                "lastName": last_name,
                "organizationName": organization_name,
                "address": address,
                "careOf": care_of,
                "zipCode": zip_code,
                "city": city,
                "country": country,
                "contactChannels": convert_and_respect_annotation_metadata(
                    object_=contact_channels, annotation=typing.Sequence[ContactChannel], direction="write"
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
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def read_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Stakeholder]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Stakeholder]
            Successful Operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/stakeholders/{encode_path_param(stakeholder_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stakeholder,
                    parse_obj_as(
                        type_=Stakeholder,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def delete_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/stakeholders/{encode_path_param(stakeholder_id)}",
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
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    def update_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        external_id_type: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        organization_name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        care_of: typing.Optional[str] = OMIT,
        zip_code: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

        id : typing.Optional[str]
            Unique identifier

        external_id : typing.Optional[str]
            External id for the stakeholder

        external_id_type : typing.Optional[str]
            Type of external id

        role : typing.Optional[str]
            Role of the stakeholder on the errand

        first_name : typing.Optional[str]
            First name

        last_name : typing.Optional[str]
            Last name

        organization_name : typing.Optional[str]
            Organization name

        address : typing.Optional[str]
            Address

        care_of : typing.Optional[str]
            Care of

        zip_code : typing.Optional[str]
            Zip code

        city : typing.Optional[str]
            City

        country : typing.Optional[str]
            Country

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            Contact channels for the stakeholder

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/stakeholders/{encode_path_param(stakeholder_id)}",
            method="PATCH",
            json={
                "id": id,
                "externalId": external_id,
                "externalIdType": external_id_type,
                "role": role,
                "firstName": first_name,
                "lastName": last_name,
                "organizationName": organization_name,
                "address": address,
                "careOf": care_of,
                "zipCode": zip_code,
                "city": city,
                "country": country,
                "contactChannels": convert_and_respect_annotation_metadata(
                    object_=contact_channels, annotation=typing.Sequence[ContactChannel], direction="write"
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
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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


class AsyncRawErrandStakeholdersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_stakeholders(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Stakeholder]]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Stakeholder]]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/stakeholders",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Stakeholder],
                    parse_obj_as(
                        type_=typing.List[Stakeholder],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def create_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        external_id_type: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        organization_name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        care_of: typing.Optional[str] = OMIT,
        zip_code: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Creates a new stakeholder on the errand

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        id : typing.Optional[str]
            Unique identifier

        external_id : typing.Optional[str]
            External id for the stakeholder

        external_id_type : typing.Optional[str]
            Type of external id

        role : typing.Optional[str]
            Role of the stakeholder on the errand

        first_name : typing.Optional[str]
            First name

        last_name : typing.Optional[str]
            Last name

        organization_name : typing.Optional[str]
            Organization name

        address : typing.Optional[str]
            Address

        care_of : typing.Optional[str]
            Care of

        zip_code : typing.Optional[str]
            Zip code

        city : typing.Optional[str]
            City

        country : typing.Optional[str]
            Country

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            Contact channels for the stakeholder

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/stakeholders",
            method="POST",
            json={
                "id": id,
                "externalId": external_id,
                "externalIdType": external_id_type,
                "role": role,
                "firstName": first_name,
                "lastName": last_name,
                "organizationName": organization_name,
                "address": address,
                "careOf": care_of,
                "zipCode": zip_code,
                "city": city,
                "country": country,
                "contactChannels": convert_and_respect_annotation_metadata(
                    object_=contact_channels, annotation=typing.Sequence[ContactChannel], direction="write"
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
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def read_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Stakeholder]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Stakeholder]
            Successful Operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/stakeholders/{encode_path_param(stakeholder_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stakeholder,
                    parse_obj_as(
                        type_=Stakeholder,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def delete_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/stakeholders/{encode_path_param(stakeholder_id)}",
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
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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

    async def update_stakeholder(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        stakeholder_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        external_id_type: typing.Optional[str] = OMIT,
        role: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        organization_name: typing.Optional[str] = OMIT,
        address: typing.Optional[str] = OMIT,
        care_of: typing.Optional[str] = OMIT,
        zip_code: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        contact_channels: typing.Optional[typing.Sequence[ContactChannel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        stakeholder_id : str

        id : typing.Optional[str]
            Unique identifier

        external_id : typing.Optional[str]
            External id for the stakeholder

        external_id_type : typing.Optional[str]
            Type of external id

        role : typing.Optional[str]
            Role of the stakeholder on the errand

        first_name : typing.Optional[str]
            First name

        last_name : typing.Optional[str]
            Last name

        organization_name : typing.Optional[str]
            Organization name

        address : typing.Optional[str]
            Address

        care_of : typing.Optional[str]
            Care of

        zip_code : typing.Optional[str]
            Zip code

        city : typing.Optional[str]
            City

        country : typing.Optional[str]
            Country

        contact_channels : typing.Optional[typing.Sequence[ContactChannel]]
            Contact channels for the stakeholder

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/stakeholders/{encode_path_param(stakeholder_id)}",
            method="PATCH",
            json={
                "id": id,
                "externalId": external_id,
                "externalIdType": external_id_type,
                "role": role,
                "firstName": first_name,
                "lastName": last_name,
                "organizationName": organization_name,
                "address": address,
                "careOf": care_of,
                "zipCode": zip_code,
                "city": city,
                "country": country,
                "contactChannels": convert_and_respect_annotation_metadata(
                    object_=contact_channels, annotation=typing.Sequence[ContactChannel], direction="write"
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
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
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
