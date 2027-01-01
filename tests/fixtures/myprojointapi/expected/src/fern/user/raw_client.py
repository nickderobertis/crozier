

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.specialty import Specialty
from .types.a3d0997507d30b809dddae561603021c_request_gender import A3D0997507D30B809Dddae561603021CRequestGender
from .types.a3d0997507d30b809dddae561603021c_response import A3D0997507D30B809Dddae561603021CResponse
from .types.aa993c0c10bb692fa7fa6f326ce2cbb4response import Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response
from .types.d8a40967986d4ecaaa24c601e38f6c16response import D8A40967986D4Ecaaa24C601E38F6C16Response
from .types.nine_hundred_three_f2e0df1a8857bee538fc055417f0request_gender import (
    NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender,
)
from .types.nine_hundred_three_f2e0df1a8857bee538fc055417f0response import (
    NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response,
)
from .types.two_dd578ff7aba2721293dac66833b27d1response import TwoDd578Ff7Aba2721293Dac66833B27D1Response
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawUserClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def _0903f2e0df1a8857bee538fc055417f0(
        self,
        *,
        name: str,
        username: str,
        email: str,
        password: str,
        lastname: typing.Optional[str] = OMIT,
        gender: typing.Optional[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender] = OMIT,
        specialty_id: typing.Optional[int] = OMIT,
        birthdate: typing.Optional[dt.date] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response]:
        """
        Parameters
        ----------
        name : str

        username : str

        email : str

        password : str

        lastname : typing.Optional[str]

        gender : typing.Optional[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender]

        specialty_id : typing.Optional[int]

        birthdate : typing.Optional[dt.date]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response]
            User registered and logged in successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "register",
            method="POST",
            json={
                "name": name,
                "lastname": lastname,
                "gender": gender,
                "username": username,
                "email": email,
                "password": password,
                "specialty_id": specialty_id,
                "birthdate": birthdate,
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
                    NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response,
                    parse_obj_as(
                        type_=NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def _2dd578ff7aba2721293dac66833b27d1(
        self, *, login: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TwoDd578Ff7Aba2721293Dac66833B27D1Response]:
        """
        Parameters
        ----------
        login : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TwoDd578Ff7Aba2721293Dac66833B27D1Response]
            User logged in successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "login",
            method="POST",
            json={
                "login": login,
                "password": password,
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
                    TwoDd578Ff7Aba2721293Dac66833B27D1Response,
                    parse_obj_as(
                        type_=TwoDd578Ff7Aba2721293Dac66833B27D1Response,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def _99e9c2c91427f6bf63c2f0ef765a768f(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "user",
            method="GET",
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

    def a3d0997507d30b809dddae561603021c(
        self,
        *,
        name: str,
        lastname: typing.Optional[str] = OMIT,
        gender: typing.Optional[A3D0997507D30B809Dddae561603021CRequestGender] = OMIT,
        specialty_id: typing.Optional[int] = OMIT,
        birthdate: typing.Optional[dt.date] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[A3D0997507D30B809Dddae561603021CResponse]:
        """
        Parameters
        ----------
        name : str

        lastname : typing.Optional[str]

        gender : typing.Optional[A3D0997507D30B809Dddae561603021CRequestGender]

        specialty_id : typing.Optional[int]

        birthdate : typing.Optional[dt.date]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[A3D0997507D30B809Dddae561603021CResponse]
            User updated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "user",
            method="PUT",
            json={
                "name": name,
                "lastname": lastname,
                "gender": gender,
                "specialty_id": specialty_id,
                "birthdate": birthdate,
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
                    A3D0997507D30B809Dddae561603021CResponse,
                    parse_obj_as(
                        type_=A3D0997507D30B809Dddae561603021CResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def _51459f545f322a4e1699b12a9779d015(
        self, *, email: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "email/verify-code",
            method="POST",
            json={
                "email": email,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def f00a621224a5ff49621a38e3eb5fa4af(
        self,
        *,
        email: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        salt: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        email : typing.Optional[str]

        code : typing.Optional[str]

        salt : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "email/verify",
            method="POST",
            json={
                "email": email,
                "code": code,
                "salt": salt,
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

    def d8a40967986d4ecaaa24c601e38f6c16(
        self, *, username: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[D8A40967986D4Ecaaa24C601E38F6C16Response]:
        """
        Parameters
        ----------
        username : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[D8A40967986D4Ecaaa24C601E38F6C16Response]
            Username is available
        """
        _response = self._client_wrapper.httpx_client.request(
            "check-username",
            method="POST",
            json={
                "username": username,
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
                    D8A40967986D4Ecaaa24C601E38F6C16Response,
                    parse_obj_as(
                        type_=D8A40967986D4Ecaaa24C601E38F6C16Response,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def aa993c0c10bb692fa7fa6f326ce2cbb4(
        self, *, avatar: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response]:
        """
        Parameters
        ----------
        avatar : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response]
            Avatar uploaded successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "user/avatar",
            method="POST",
            data={},
            files={
                **({"avatar": avatar} if avatar is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response,
                    parse_obj_as(
                        type_=Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def _1c53ec4a610b6f01266c0f838697fb42(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "user/avatar",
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

    def _8fa33b3d9347ed8515b422c116fe5722(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Specialty]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Specialty]]
            List of specialties
        """
        _response = self._client_wrapper.httpx_client.request(
            "specialties",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Specialty],
                    parse_obj_as(
                        type_=typing.List[Specialty],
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


class AsyncRawUserClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def _0903f2e0df1a8857bee538fc055417f0(
        self,
        *,
        name: str,
        username: str,
        email: str,
        password: str,
        lastname: typing.Optional[str] = OMIT,
        gender: typing.Optional[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender] = OMIT,
        specialty_id: typing.Optional[int] = OMIT,
        birthdate: typing.Optional[dt.date] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response]:
        """
        Parameters
        ----------
        name : str

        username : str

        email : str

        password : str

        lastname : typing.Optional[str]

        gender : typing.Optional[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender]

        specialty_id : typing.Optional[int]

        birthdate : typing.Optional[dt.date]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response]
            User registered and logged in successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "register",
            method="POST",
            json={
                "name": name,
                "lastname": lastname,
                "gender": gender,
                "username": username,
                "email": email,
                "password": password,
                "specialty_id": specialty_id,
                "birthdate": birthdate,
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
                    NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response,
                    parse_obj_as(
                        type_=NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def _2dd578ff7aba2721293dac66833b27d1(
        self, *, login: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TwoDd578Ff7Aba2721293Dac66833B27D1Response]:
        """
        Parameters
        ----------
        login : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TwoDd578Ff7Aba2721293Dac66833B27D1Response]
            User logged in successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "login",
            method="POST",
            json={
                "login": login,
                "password": password,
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
                    TwoDd578Ff7Aba2721293Dac66833B27D1Response,
                    parse_obj_as(
                        type_=TwoDd578Ff7Aba2721293Dac66833B27D1Response,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def _99e9c2c91427f6bf63c2f0ef765a768f(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "user",
            method="GET",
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

    async def a3d0997507d30b809dddae561603021c(
        self,
        *,
        name: str,
        lastname: typing.Optional[str] = OMIT,
        gender: typing.Optional[A3D0997507D30B809Dddae561603021CRequestGender] = OMIT,
        specialty_id: typing.Optional[int] = OMIT,
        birthdate: typing.Optional[dt.date] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[A3D0997507D30B809Dddae561603021CResponse]:
        """
        Parameters
        ----------
        name : str

        lastname : typing.Optional[str]

        gender : typing.Optional[A3D0997507D30B809Dddae561603021CRequestGender]

        specialty_id : typing.Optional[int]

        birthdate : typing.Optional[dt.date]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[A3D0997507D30B809Dddae561603021CResponse]
            User updated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "user",
            method="PUT",
            json={
                "name": name,
                "lastname": lastname,
                "gender": gender,
                "specialty_id": specialty_id,
                "birthdate": birthdate,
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
                    A3D0997507D30B809Dddae561603021CResponse,
                    parse_obj_as(
                        type_=A3D0997507D30B809Dddae561603021CResponse,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def _51459f545f322a4e1699b12a9779d015(
        self, *, email: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "email/verify-code",
            method="POST",
            json={
                "email": email,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def f00a621224a5ff49621a38e3eb5fa4af(
        self,
        *,
        email: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        salt: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        email : typing.Optional[str]

        code : typing.Optional[str]

        salt : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "email/verify",
            method="POST",
            json={
                "email": email,
                "code": code,
                "salt": salt,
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

    async def d8a40967986d4ecaaa24c601e38f6c16(
        self, *, username: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[D8A40967986D4Ecaaa24C601E38F6C16Response]:
        """
        Parameters
        ----------
        username : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[D8A40967986D4Ecaaa24C601E38F6C16Response]
            Username is available
        """
        _response = await self._client_wrapper.httpx_client.request(
            "check-username",
            method="POST",
            json={
                "username": username,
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
                    D8A40967986D4Ecaaa24C601E38F6C16Response,
                    parse_obj_as(
                        type_=D8A40967986D4Ecaaa24C601E38F6C16Response,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def aa993c0c10bb692fa7fa6f326ce2cbb4(
        self, *, avatar: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response]:
        """
        Parameters
        ----------
        avatar : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response]
            Avatar uploaded successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "user/avatar",
            method="POST",
            data={},
            files={
                **({"avatar": avatar} if avatar is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response,
                    parse_obj_as(
                        type_=Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response,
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def _1c53ec4a610b6f01266c0f838697fb42(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "user/avatar",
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

    async def _8fa33b3d9347ed8515b422c116fe5722(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Specialty]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Specialty]]
            List of specialties
        """
        _response = await self._client_wrapper.httpx_client.request(
            "specialties",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Specialty],
                    parse_obj_as(
                        type_=typing.List[Specialty],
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
