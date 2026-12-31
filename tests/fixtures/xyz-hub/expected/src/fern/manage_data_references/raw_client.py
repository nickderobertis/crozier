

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
from ..types.data_reference import DataReference
from ..types.error import Error
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawManageDataReferencesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def query_data_references(
        self,
        *,
        entity_id: str,
        only_stale: typing.Optional[bool] = None,
        start_version: typing.Optional[int] = None,
        end_version: typing.Optional[int] = None,
        source_system: typing.Optional[str] = None,
        target_system: typing.Optional[str] = None,
        content_type: typing.Optional[str] = None,
        object_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[DataReference]]:
        """
        Queries for Data References

        Parameters
        ----------
        entity_id : str

        only_stale : typing.Optional[bool]
            If set to true, only stale Data References are returned. Default is false.

        start_version : typing.Optional[int]

        end_version : typing.Optional[int]

        source_system : typing.Optional[str]

        target_system : typing.Optional[str]

        content_type : typing.Optional[str]

        object_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[DataReference]]
            Data Reference list
        """
        _response = self._client_wrapper.httpx_client.request(
            "references",
            method="GET",
            params={
                "entityId": entity_id,
                "onlyStale": only_stale,
                "startVersion": start_version,
                "endVersion": end_version,
                "sourceSystem": source_system,
                "targetSystem": target_system,
                "contentType": content_type,
                "objectType": object_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DataReference],
                    parse_obj_as(
                        type_=typing.List[DataReference],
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

    def create_data_reference(
        self,
        *,
        entity_id: str,
        is_patch: bool,
        end_version: int,
        object_type: str,
        content_type: str,
        location: str,
        source_system: str,
        target_system: str,
        id: typing.Optional[str] = OMIT,
        start_version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DataReference]:
        """
        Creates a Data Reference

        Parameters
        ----------
        entity_id : str
            HERE entity identifier (HRN format)

        is_patch : bool
            Indicates whether this reference represents a patch dataset

        end_version : int
            Ending version of data

        object_type : str
            Type of stored objects

        content_type : str
            MIME type of stored content

        location : str
            Storage location URI

        source_system : str
            Source system name

        target_system : str
            Target system name

        id : typing.Optional[str]
            Unique identifier. If not provided, it will be generated automatically.

        start_version : typing.Optional[int]
            Starting version of data (optional)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DataReference]
            A Data Reference
        """
        _response = self._client_wrapper.httpx_client.request(
            "references",
            method="POST",
            json={
                "id": id,
                "entityId": entity_id,
                "isPatch": is_patch,
                "startVersion": start_version,
                "endVersion": end_version,
                "objectType": object_type,
                "contentType": content_type,
                "location": location,
                "sourceSystem": source_system,
                "targetSystem": target_system,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DataReference,
                    parse_obj_as(
                        type_=DataReference,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_data_reference(
        self, reference_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DataReference]:
        """
        Gets a single Data Reference

        Parameters
        ----------
        reference_id : str
            The unique identifier of the Data Reference.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DataReference]
            A Data Reference
        """
        _response = self._client_wrapper.httpx_client.request(
            f"references/{encode_path_param(reference_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DataReference,
                    parse_obj_as(
                        type_=DataReference,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def delete_data_reference(
        self, reference_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes a single Data Reference

        Parameters
        ----------
        reference_id : str
            The unique identifier of the Data Reference.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"references/{encode_path_param(reference_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawManageDataReferencesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def query_data_references(
        self,
        *,
        entity_id: str,
        only_stale: typing.Optional[bool] = None,
        start_version: typing.Optional[int] = None,
        end_version: typing.Optional[int] = None,
        source_system: typing.Optional[str] = None,
        target_system: typing.Optional[str] = None,
        content_type: typing.Optional[str] = None,
        object_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[DataReference]]:
        """
        Queries for Data References

        Parameters
        ----------
        entity_id : str

        only_stale : typing.Optional[bool]
            If set to true, only stale Data References are returned. Default is false.

        start_version : typing.Optional[int]

        end_version : typing.Optional[int]

        source_system : typing.Optional[str]

        target_system : typing.Optional[str]

        content_type : typing.Optional[str]

        object_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[DataReference]]
            Data Reference list
        """
        _response = await self._client_wrapper.httpx_client.request(
            "references",
            method="GET",
            params={
                "entityId": entity_id,
                "onlyStale": only_stale,
                "startVersion": start_version,
                "endVersion": end_version,
                "sourceSystem": source_system,
                "targetSystem": target_system,
                "contentType": content_type,
                "objectType": object_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DataReference],
                    parse_obj_as(
                        type_=typing.List[DataReference],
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

    async def create_data_reference(
        self,
        *,
        entity_id: str,
        is_patch: bool,
        end_version: int,
        object_type: str,
        content_type: str,
        location: str,
        source_system: str,
        target_system: str,
        id: typing.Optional[str] = OMIT,
        start_version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DataReference]:
        """
        Creates a Data Reference

        Parameters
        ----------
        entity_id : str
            HERE entity identifier (HRN format)

        is_patch : bool
            Indicates whether this reference represents a patch dataset

        end_version : int
            Ending version of data

        object_type : str
            Type of stored objects

        content_type : str
            MIME type of stored content

        location : str
            Storage location URI

        source_system : str
            Source system name

        target_system : str
            Target system name

        id : typing.Optional[str]
            Unique identifier. If not provided, it will be generated automatically.

        start_version : typing.Optional[int]
            Starting version of data (optional)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DataReference]
            A Data Reference
        """
        _response = await self._client_wrapper.httpx_client.request(
            "references",
            method="POST",
            json={
                "id": id,
                "entityId": entity_id,
                "isPatch": is_patch,
                "startVersion": start_version,
                "endVersion": end_version,
                "objectType": object_type,
                "contentType": content_type,
                "location": location,
                "sourceSystem": source_system,
                "targetSystem": target_system,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DataReference,
                    parse_obj_as(
                        type_=DataReference,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_data_reference(
        self, reference_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DataReference]:
        """
        Gets a single Data Reference

        Parameters
        ----------
        reference_id : str
            The unique identifier of the Data Reference.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DataReference]
            A Data Reference
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"references/{encode_path_param(reference_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DataReference,
                    parse_obj_as(
                        type_=DataReference,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def delete_data_reference(
        self, reference_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes a single Data Reference

        Parameters
        ----------
        reference_id : str
            The unique identifier of the Data Reference.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"references/{encode_path_param(reference_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
