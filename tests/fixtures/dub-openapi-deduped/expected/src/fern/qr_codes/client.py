

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawQrCodesClient, RawQrCodesClient
from .types.get_qr_code_request_level import GetQrCodeRequestLevel


class QrCodesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawQrCodesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawQrCodesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawQrCodesClient
        """
        return self._raw_client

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
    ) -> typing.Iterator[bytes]:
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
        typing.Iterator[bytes]
            The QR code

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.qr_codes.get_qr_code()
        """
        with self._raw_client.get_qr_code(
            url=url,
            logo=logo,
            size=size,
            level=level,
            fg_color=fg_color,
            bg_color=bg_color,
            hide_logo=hide_logo,
            margin=margin,
            include_margin=include_margin,
            request_options=request_options,
        ) as r:
            yield from r.data


class AsyncQrCodesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawQrCodesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawQrCodesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawQrCodesClient
        """
        return self._raw_client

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
    ) -> typing.AsyncIterator[bytes]:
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
        typing.AsyncIterator[bytes]
            The QR code

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.qr_codes.get_qr_code()


        asyncio.run(main())
        """
        async with self._raw_client.get_qr_code(
            url=url,
            logo=logo,
            size=size,
            level=level,
            fg_color=fg_color,
            bg_color=bg_color,
            hide_logo=hide_logo,
            margin=margin,
            include_margin=include_margin,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk
