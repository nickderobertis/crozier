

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
from ..types.alter import Alter
from ..types.alter_birthday import AlterBirthday
from ..types.delete_alter_image_response import DeleteAlterImageResponse
from ..types.paginated_affiliation_response import PaginatedAffiliationResponse
from ..types.paginated_alter_response import PaginatedAlterResponse
from ..types.reorder_alter_images_response import ReorderAlterImagesResponse
from ..types.subsystem import Subsystem
from .types.upload_alter_image_request_body import UploadAlterImageRequestBody
from .types.upload_alter_image_response import UploadAlterImageResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAltersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_alters(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        subsystem_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedAlterResponse]:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        subsystem_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedAlterResponse]
            Paginated alters
        """
        _response = self._client_wrapper.httpx_client.request(
            "alters",
            method="GET",
            params={
                "page": page,
                "perPage": per_page,
                "search": search,
                "subsystemId": subsystem_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedAlterResponse,
                    parse_obj_as(
                        type_=PaginatedAlterResponse,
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

    def create_alter(
        self,
        *,
        name: str,
        surname: typing.Optional[str] = OMIT,
        pronouns: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        age: typing.Optional[str] = OMIT,
        gender: typing.Optional[str] = OMIT,
        birthday: typing.Optional[str] = OMIT,
        sexuality: typing.Optional[str] = OMIT,
        species: typing.Optional[str] = OMIT,
        alter_type: typing.Optional[str] = OMIT,
        job: typing.Optional[str] = OMIT,
        weapon: typing.Optional[str] = OMIT,
        system_roles: typing.Optional[typing.Sequence[str]] = OMIT,
        is_system_host: typing.Optional[bool] = OMIT,
        is_dormant: typing.Optional[bool] = OMIT,
        is_merged: typing.Optional[bool] = OMIT,
        soul_songs: typing.Optional[typing.Sequence[str]] = OMIT,
        interests: typing.Optional[typing.Sequence[str]] = OMIT,
        triggers: typing.Optional[typing.Sequence[str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Alter]:
        """
        Parameters
        ----------
        name : str

        surname : typing.Optional[str]

        pronouns : typing.Optional[str]

        description : typing.Optional[str]

        age : typing.Optional[str]

        gender : typing.Optional[str]

        birthday : typing.Optional[str]

        sexuality : typing.Optional[str]

        species : typing.Optional[str]

        alter_type : typing.Optional[str]

        job : typing.Optional[str]

        weapon : typing.Optional[str]

        system_roles : typing.Optional[typing.Sequence[str]]

        is_system_host : typing.Optional[bool]

        is_dormant : typing.Optional[bool]

        is_merged : typing.Optional[bool]

        soul_songs : typing.Optional[typing.Sequence[str]]

        interests : typing.Optional[typing.Sequence[str]]

        triggers : typing.Optional[typing.Sequence[str]]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Alter]
            Created alter
        """
        _response = self._client_wrapper.httpx_client.request(
            "alters",
            method="POST",
            json={
                "name": name,
                "surname": surname,
                "pronouns": pronouns,
                "description": description,
                "age": age,
                "gender": gender,
                "birthday": birthday,
                "sexuality": sexuality,
                "species": species,
                "alterType": alter_type,
                "job": job,
                "weapon": weapon,
                "systemRoles": system_roles,
                "isSystemHost": is_system_host,
                "isDormant": is_dormant,
                "isMerged": is_merged,
                "soulSongs": soul_songs,
                "interests": interests,
                "triggers": triggers,
                "notes": notes,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Alter,
                    parse_obj_as(
                        type_=Alter,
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

    def list_alter_birthdays(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AlterBirthday]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AlterBirthday]]
            List of alter birthdays
        """
        _response = self._client_wrapper.httpx_client.request(
            "alters/birthdays",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AlterBirthday],
                    parse_obj_as(
                        type_=typing.List[AlterBirthday],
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

    def get_alter(
        self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Alter]:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Alter]
            Alter
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Alter,
                    parse_obj_as(
                        type_=Alter,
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

    def delete_alter(
        self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}",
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

    def update_alter(
        self,
        alter_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        surname: typing.Optional[str] = OMIT,
        pronouns: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        age: typing.Optional[str] = OMIT,
        gender: typing.Optional[str] = OMIT,
        birthday: typing.Optional[str] = OMIT,
        sexuality: typing.Optional[str] = OMIT,
        species: typing.Optional[str] = OMIT,
        alter_type: typing.Optional[str] = OMIT,
        job: typing.Optional[str] = OMIT,
        weapon: typing.Optional[str] = OMIT,
        system_roles: typing.Optional[typing.Sequence[str]] = OMIT,
        is_system_host: typing.Optional[bool] = OMIT,
        is_dormant: typing.Optional[bool] = OMIT,
        is_merged: typing.Optional[bool] = OMIT,
        soul_songs: typing.Optional[typing.Sequence[str]] = OMIT,
        interests: typing.Optional[typing.Sequence[str]] = OMIT,
        triggers: typing.Optional[typing.Sequence[str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Alter]:
        """
        Parameters
        ----------
        alter_id : str

        name : typing.Optional[str]

        surname : typing.Optional[str]

        pronouns : typing.Optional[str]

        description : typing.Optional[str]

        age : typing.Optional[str]

        gender : typing.Optional[str]

        birthday : typing.Optional[str]

        sexuality : typing.Optional[str]

        species : typing.Optional[str]

        alter_type : typing.Optional[str]

        job : typing.Optional[str]

        weapon : typing.Optional[str]

        system_roles : typing.Optional[typing.Sequence[str]]

        is_system_host : typing.Optional[bool]

        is_dormant : typing.Optional[bool]

        is_merged : typing.Optional[bool]

        soul_songs : typing.Optional[typing.Sequence[str]]

        interests : typing.Optional[typing.Sequence[str]]

        triggers : typing.Optional[typing.Sequence[str]]

        notes : typing.Optional[str]

        images : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Alter]
            Updated alter
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}",
            method="PATCH",
            json={
                "name": name,
                "surname": surname,
                "pronouns": pronouns,
                "description": description,
                "age": age,
                "gender": gender,
                "birthday": birthday,
                "sexuality": sexuality,
                "species": species,
                "alterType": alter_type,
                "job": job,
                "weapon": weapon,
                "systemRoles": system_roles,
                "isSystemHost": is_system_host,
                "isDormant": is_dormant,
                "isMerged": is_merged,
                "soulSongs": soul_songs,
                "interests": interests,
                "triggers": triggers,
                "notes": notes,
                "images": images,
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
                    Alter,
                    parse_obj_as(
                        type_=Alter,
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

    def upload_alter_image(
        self,
        alter_id: str,
        *,
        request: UploadAlterImageRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UploadAlterImageResponse]:
        """
        Parameters
        ----------
        alter_id : str

        request : UploadAlterImageRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UploadAlterImageResponse]
            Image(s) uploaded
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/image",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=UploadAlterImageRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UploadAlterImageResponse,
                    parse_obj_as(
                        type_=UploadAlterImageResponse,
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

    def delete_alter_image(
        self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/image",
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

    def delete_alter_image_by_id(
        self, alter_id: str, image_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteAlterImageResponse]:
        """
        Parameters
        ----------
        alter_id : str

        image_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteAlterImageResponse]
            Image removed
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/image/{encode_path_param(image_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteAlterImageResponse,
                    parse_obj_as(
                        type_=DeleteAlterImageResponse,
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

    def reorder_alter_images(
        self, alter_id: str, *, image_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReorderAlterImagesResponse]:
        """
        Parameters
        ----------
        alter_id : str

        image_ids : typing.Sequence[str]
            Array of image IDs in desired order (first becomes primary)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReorderAlterImagesResponse]
            Images reordered
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/images/reorder",
            method="POST",
            json={
                "imageIds": image_ids,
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
                    ReorderAlterImagesResponse,
                    parse_obj_as(
                        type_=ReorderAlterImagesResponse,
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

    def get_alter_affiliations(
        self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PaginatedAffiliationResponse]:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedAffiliationResponse]
            Affiliations
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/affiliations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedAffiliationResponse,
                    parse_obj_as(
                        type_=PaginatedAffiliationResponse,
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

    def set_alter_affiliations(
        self,
        alter_id: str,
        *,
        affiliation_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedAffiliationResponse]:
        """
        Parameters
        ----------
        alter_id : str

        affiliation_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedAffiliationResponse]
            Updated affiliations
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/affiliations",
            method="PUT",
            json={
                "affiliationIds": affiliation_ids,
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
                    PaginatedAffiliationResponse,
                    parse_obj_as(
                        type_=PaginatedAffiliationResponse,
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

    def remove_alter_affiliation(
        self, alter_id: str, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        alter_id : str

        affiliation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/affiliations/{encode_path_param(affiliation_id)}",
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

    def set_alter_subsystem(
        self, alter_id_: str, *, alter_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Optional[Subsystem]]:
        """
        Assigns a subsystem to the alter. Omit body or send empty to remove.

        Parameters
        ----------
        alter_id_ : str

        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[Subsystem]]
            Updated subsystem
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id_)}/subsystem",
            method="PUT",
            json={
                "alterId": alter_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[Subsystem],
                    parse_obj_as(
                        type_=typing.Optional[Subsystem],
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


class AsyncRawAltersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_alters(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        subsystem_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedAlterResponse]:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        subsystem_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedAlterResponse]
            Paginated alters
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alters",
            method="GET",
            params={
                "page": page,
                "perPage": per_page,
                "search": search,
                "subsystemId": subsystem_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedAlterResponse,
                    parse_obj_as(
                        type_=PaginatedAlterResponse,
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

    async def create_alter(
        self,
        *,
        name: str,
        surname: typing.Optional[str] = OMIT,
        pronouns: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        age: typing.Optional[str] = OMIT,
        gender: typing.Optional[str] = OMIT,
        birthday: typing.Optional[str] = OMIT,
        sexuality: typing.Optional[str] = OMIT,
        species: typing.Optional[str] = OMIT,
        alter_type: typing.Optional[str] = OMIT,
        job: typing.Optional[str] = OMIT,
        weapon: typing.Optional[str] = OMIT,
        system_roles: typing.Optional[typing.Sequence[str]] = OMIT,
        is_system_host: typing.Optional[bool] = OMIT,
        is_dormant: typing.Optional[bool] = OMIT,
        is_merged: typing.Optional[bool] = OMIT,
        soul_songs: typing.Optional[typing.Sequence[str]] = OMIT,
        interests: typing.Optional[typing.Sequence[str]] = OMIT,
        triggers: typing.Optional[typing.Sequence[str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Alter]:
        """
        Parameters
        ----------
        name : str

        surname : typing.Optional[str]

        pronouns : typing.Optional[str]

        description : typing.Optional[str]

        age : typing.Optional[str]

        gender : typing.Optional[str]

        birthday : typing.Optional[str]

        sexuality : typing.Optional[str]

        species : typing.Optional[str]

        alter_type : typing.Optional[str]

        job : typing.Optional[str]

        weapon : typing.Optional[str]

        system_roles : typing.Optional[typing.Sequence[str]]

        is_system_host : typing.Optional[bool]

        is_dormant : typing.Optional[bool]

        is_merged : typing.Optional[bool]

        soul_songs : typing.Optional[typing.Sequence[str]]

        interests : typing.Optional[typing.Sequence[str]]

        triggers : typing.Optional[typing.Sequence[str]]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Alter]
            Created alter
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alters",
            method="POST",
            json={
                "name": name,
                "surname": surname,
                "pronouns": pronouns,
                "description": description,
                "age": age,
                "gender": gender,
                "birthday": birthday,
                "sexuality": sexuality,
                "species": species,
                "alterType": alter_type,
                "job": job,
                "weapon": weapon,
                "systemRoles": system_roles,
                "isSystemHost": is_system_host,
                "isDormant": is_dormant,
                "isMerged": is_merged,
                "soulSongs": soul_songs,
                "interests": interests,
                "triggers": triggers,
                "notes": notes,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Alter,
                    parse_obj_as(
                        type_=Alter,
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

    async def list_alter_birthdays(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AlterBirthday]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AlterBirthday]]
            List of alter birthdays
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alters/birthdays",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AlterBirthday],
                    parse_obj_as(
                        type_=typing.List[AlterBirthday],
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

    async def get_alter(
        self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Alter]:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Alter]
            Alter
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Alter,
                    parse_obj_as(
                        type_=Alter,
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

    async def delete_alter(
        self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}",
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

    async def update_alter(
        self,
        alter_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        surname: typing.Optional[str] = OMIT,
        pronouns: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        age: typing.Optional[str] = OMIT,
        gender: typing.Optional[str] = OMIT,
        birthday: typing.Optional[str] = OMIT,
        sexuality: typing.Optional[str] = OMIT,
        species: typing.Optional[str] = OMIT,
        alter_type: typing.Optional[str] = OMIT,
        job: typing.Optional[str] = OMIT,
        weapon: typing.Optional[str] = OMIT,
        system_roles: typing.Optional[typing.Sequence[str]] = OMIT,
        is_system_host: typing.Optional[bool] = OMIT,
        is_dormant: typing.Optional[bool] = OMIT,
        is_merged: typing.Optional[bool] = OMIT,
        soul_songs: typing.Optional[typing.Sequence[str]] = OMIT,
        interests: typing.Optional[typing.Sequence[str]] = OMIT,
        triggers: typing.Optional[typing.Sequence[str]] = OMIT,
        notes: typing.Optional[str] = OMIT,
        images: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Alter]:
        """
        Parameters
        ----------
        alter_id : str

        name : typing.Optional[str]

        surname : typing.Optional[str]

        pronouns : typing.Optional[str]

        description : typing.Optional[str]

        age : typing.Optional[str]

        gender : typing.Optional[str]

        birthday : typing.Optional[str]

        sexuality : typing.Optional[str]

        species : typing.Optional[str]

        alter_type : typing.Optional[str]

        job : typing.Optional[str]

        weapon : typing.Optional[str]

        system_roles : typing.Optional[typing.Sequence[str]]

        is_system_host : typing.Optional[bool]

        is_dormant : typing.Optional[bool]

        is_merged : typing.Optional[bool]

        soul_songs : typing.Optional[typing.Sequence[str]]

        interests : typing.Optional[typing.Sequence[str]]

        triggers : typing.Optional[typing.Sequence[str]]

        notes : typing.Optional[str]

        images : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Alter]
            Updated alter
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}",
            method="PATCH",
            json={
                "name": name,
                "surname": surname,
                "pronouns": pronouns,
                "description": description,
                "age": age,
                "gender": gender,
                "birthday": birthday,
                "sexuality": sexuality,
                "species": species,
                "alterType": alter_type,
                "job": job,
                "weapon": weapon,
                "systemRoles": system_roles,
                "isSystemHost": is_system_host,
                "isDormant": is_dormant,
                "isMerged": is_merged,
                "soulSongs": soul_songs,
                "interests": interests,
                "triggers": triggers,
                "notes": notes,
                "images": images,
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
                    Alter,
                    parse_obj_as(
                        type_=Alter,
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

    async def upload_alter_image(
        self,
        alter_id: str,
        *,
        request: UploadAlterImageRequestBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UploadAlterImageResponse]:
        """
        Parameters
        ----------
        alter_id : str

        request : UploadAlterImageRequestBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UploadAlterImageResponse]
            Image(s) uploaded
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/image",
            method="PUT",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=UploadAlterImageRequestBody, direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UploadAlterImageResponse,
                    parse_obj_as(
                        type_=UploadAlterImageResponse,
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

    async def delete_alter_image(
        self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/image",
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

    async def delete_alter_image_by_id(
        self, alter_id: str, image_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteAlterImageResponse]:
        """
        Parameters
        ----------
        alter_id : str

        image_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteAlterImageResponse]
            Image removed
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/image/{encode_path_param(image_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteAlterImageResponse,
                    parse_obj_as(
                        type_=DeleteAlterImageResponse,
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

    async def reorder_alter_images(
        self, alter_id: str, *, image_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReorderAlterImagesResponse]:
        """
        Parameters
        ----------
        alter_id : str

        image_ids : typing.Sequence[str]
            Array of image IDs in desired order (first becomes primary)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReorderAlterImagesResponse]
            Images reordered
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/images/reorder",
            method="POST",
            json={
                "imageIds": image_ids,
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
                    ReorderAlterImagesResponse,
                    parse_obj_as(
                        type_=ReorderAlterImagesResponse,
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

    async def get_alter_affiliations(
        self, alter_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PaginatedAffiliationResponse]:
        """
        Parameters
        ----------
        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedAffiliationResponse]
            Affiliations
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/affiliations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedAffiliationResponse,
                    parse_obj_as(
                        type_=PaginatedAffiliationResponse,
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

    async def set_alter_affiliations(
        self,
        alter_id: str,
        *,
        affiliation_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedAffiliationResponse]:
        """
        Parameters
        ----------
        alter_id : str

        affiliation_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedAffiliationResponse]
            Updated affiliations
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/affiliations",
            method="PUT",
            json={
                "affiliationIds": affiliation_ids,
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
                    PaginatedAffiliationResponse,
                    parse_obj_as(
                        type_=PaginatedAffiliationResponse,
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

    async def remove_alter_affiliation(
        self, alter_id: str, affiliation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        alter_id : str

        affiliation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id)}/affiliations/{encode_path_param(affiliation_id)}",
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

    async def set_alter_subsystem(
        self, alter_id_: str, *, alter_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Optional[Subsystem]]:
        """
        Assigns a subsystem to the alter. Omit body or send empty to remove.

        Parameters
        ----------
        alter_id_ : str

        alter_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[Subsystem]]
            Updated subsystem
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alters/{encode_path_param(alter_id_)}/subsystem",
            method="PUT",
            json={
                "alterId": alter_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[Subsystem],
                    parse_obj_as(
                        type_=typing.Optional[Subsystem],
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
