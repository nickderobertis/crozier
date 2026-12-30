

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.label import Label
from .raw_client import AsyncRawLabelsClient, RawLabelsClient


OMIT = typing.cast(typing.Any, ...)


class LabelsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLabelsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLabelsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLabelsClient
        """
        return self._raw_client

    def update(
        self,
        file_id: str,
        label_key_: str,
        *,
        key: typing.Optional[str] = None,
        label_key: typing.Optional[str] = OMIT,
        value: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Label:
        """
        Parameters
        ----------
        file_id : str

        label_key_ : str

        key : typing.Optional[str]

        label_key : typing.Optional[str]

        value : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Label
            ok

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.labels.update(
            file_id="fileId",
            label_key_="labelKey",
        )
        """
        _response = self._raw_client.update(
            file_id, label_key_, key=key, label_key=label_key, value=value, request_options=request_options
        )
        return _response.data


class AsyncLabelsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLabelsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLabelsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLabelsClient
        """
        return self._raw_client

    async def update(
        self,
        file_id: str,
        label_key_: str,
        *,
        key: typing.Optional[str] = None,
        label_key: typing.Optional[str] = OMIT,
        value: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Label:
        """
        Parameters
        ----------
        file_id : str

        label_key_ : str

        key : typing.Optional[str]

        label_key : typing.Optional[str]

        value : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Label
            ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.labels.update(
                file_id="fileId",
                label_key_="labelKey",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            file_id, label_key_, key=key, label_key=label_key, value=value, request_options=request_options
        )
        return _response.data
