

import contextlib
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.gone_error import GoneError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.conflict_error_body import ConflictErrorBody
from ..types.forbidden_error_body import ForbiddenErrorBody
from ..types.gone_error_body import GoneErrorBody
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.too_many_requests_error_body import TooManyRequestsErrorBody
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from ..types.unprocessable_entity_error_body import UnprocessableEntityErrorBody
from .types.get_qr_code_request_level import GetQrCodeRequestLevel
from pydantic import ValidationError


class RawQrCodesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.contextmanager
    def get_qr_code(
        self,
        *,
        url: str,
        logo: typing.Optional[str] = None,
        size: typing.Optional[float] = None,
        level: typing.Optional[GetQrCodeRequestLevel] = None,
        fg_color: typing.Optional[str] = None,
        bg_color: typing.Optional[str] = None,
        hide_logo: typing.Optional[bool] = None,
        margin: typing.Optional[float] = None,
        include_margin: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Retrieve a QR code for a link.

        Parameters
        ----------
        url : str
            The URL to generate a QR code for.

        logo : typing.Optional[str]
            The logo to include in the QR code. Can only be used with a paid plan on Dub.co.

        size : typing.Optional[float]
            The size of the QR code in pixels. Defaults to `600` if not provided.

        level : typing.Optional[GetQrCodeRequestLevel]
            The level of error correction to use for the QR code. Defaults to `L` if not provided.

        fg_color : typing.Optional[str]
            The foreground color of the QR code in hex format. Defaults to `#000000` if not provided.

        bg_color : typing.Optional[str]
            The background color of the QR code in hex format. Defaults to `#ffffff` if not provided.

        hide_logo : typing.Optional[bool]
            Whether to hide the logo in the QR code. Can only be used with a paid plan on Dub.co.

        margin : typing.Optional[float]
            The size of the margin around the QR code. Defaults to 2 if not provided.

        include_margin : typing.Optional[bool]
            DEPRECATED: Margin is included by default. Use the `margin` prop to customize the margin size.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            The QR code
        """
        with self._client_wrapper.httpx_client.stream(
            "qr",
            method="GET",
            params={
                "url": url,
                "logo": logo,
                "size": size,
                "level": level,
                "fgColor": fg_color,
                "bgColor": bg_color,
                "hideLogo": hide_logo,
                "margin": margin,
                "includeMargin": include_margin,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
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
                    if _response.status_code == 401:
                        raise UnauthorizedError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                UnauthorizedErrorBody,
                                parse_obj_as(
                                    type_=UnauthorizedErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 403:
                        raise ForbiddenError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ForbiddenErrorBody,
                                parse_obj_as(
                                    type_=ForbiddenErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 404:
                        raise NotFoundError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                NotFoundErrorBody,
                                parse_obj_as(
                                    type_=NotFoundErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 409:
                        raise ConflictError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ConflictErrorBody,
                                parse_obj_as(
                                    type_=ConflictErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 410:
                        raise GoneError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GoneErrorBody,
                                parse_obj_as(
                                    type_=GoneErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 422:
                        raise UnprocessableEntityError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                UnprocessableEntityErrorBody,
                                parse_obj_as(
                                    type_=UnprocessableEntityErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 429:
                        raise TooManyRequestsError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                TooManyRequestsErrorBody,
                                parse_obj_as(
                                    type_=TooManyRequestsErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 500:
                        raise InternalServerError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                InternalServerErrorBody,
                                parse_obj_as(
                                    type_=InternalServerErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()


class AsyncRawQrCodesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.asynccontextmanager
    async def get_qr_code(
        self,
        *,
        url: str,
        logo: typing.Optional[str] = None,
        size: typing.Optional[float] = None,
        level: typing.Optional[GetQrCodeRequestLevel] = None,
        fg_color: typing.Optional[str] = None,
        bg_color: typing.Optional[str] = None,
        hide_logo: typing.Optional[bool] = None,
        margin: typing.Optional[float] = None,
        include_margin: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Retrieve a QR code for a link.

        Parameters
        ----------
        url : str
            The URL to generate a QR code for.

        logo : typing.Optional[str]
            The logo to include in the QR code. Can only be used with a paid plan on Dub.co.

        size : typing.Optional[float]
            The size of the QR code in pixels. Defaults to `600` if not provided.

        level : typing.Optional[GetQrCodeRequestLevel]
            The level of error correction to use for the QR code. Defaults to `L` if not provided.

        fg_color : typing.Optional[str]
            The foreground color of the QR code in hex format. Defaults to `#000000` if not provided.

        bg_color : typing.Optional[str]
            The background color of the QR code in hex format. Defaults to `#ffffff` if not provided.

        hide_logo : typing.Optional[bool]
            Whether to hide the logo in the QR code. Can only be used with a paid plan on Dub.co.

        margin : typing.Optional[float]
            The size of the margin around the QR code. Defaults to 2 if not provided.

        include_margin : typing.Optional[bool]
            DEPRECATED: Margin is included by default. Use the `margin` prop to customize the margin size.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            The QR code
        """
        async with self._client_wrapper.httpx_client.stream(
            "qr",
            method="GET",
            params={
                "url": url,
                "logo": logo,
                "size": size,
                "level": level,
                "fgColor": fg_color,
                "bgColor": bg_color,
                "hideLogo": hide_logo,
                "margin": margin,
                "includeMargin": include_margin,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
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
                    if _response.status_code == 401:
                        raise UnauthorizedError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                UnauthorizedErrorBody,
                                parse_obj_as(
                                    type_=UnauthorizedErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 403:
                        raise ForbiddenError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ForbiddenErrorBody,
                                parse_obj_as(
                                    type_=ForbiddenErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 404:
                        raise NotFoundError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                NotFoundErrorBody,
                                parse_obj_as(
                                    type_=NotFoundErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 409:
                        raise ConflictError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                ConflictErrorBody,
                                parse_obj_as(
                                    type_=ConflictErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 410:
                        raise GoneError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                GoneErrorBody,
                                parse_obj_as(
                                    type_=GoneErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 422:
                        raise UnprocessableEntityError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                UnprocessableEntityErrorBody,
                                parse_obj_as(
                                    type_=UnprocessableEntityErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 429:
                        raise TooManyRequestsError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                TooManyRequestsErrorBody,
                                parse_obj_as(
                                    type_=TooManyRequestsErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    if _response.status_code == 500:
                        raise InternalServerError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                InternalServerErrorBody,
                                parse_obj_as(
                                    type_=InternalServerErrorBody,
                                    object_=_response.json(),
                                ),
                            ),
                        )
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()
