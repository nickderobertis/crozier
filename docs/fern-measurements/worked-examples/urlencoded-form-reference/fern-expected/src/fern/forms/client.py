

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.pet import Pet
from .raw_client import AsyncRawFormsClient, RawFormsClient


OMIT = typing.cast(typing.Any, ...)


class FormsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFormsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFormsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFormsClient
        """
        return self._raw_client

    def submit_form(
        self,
        *,
        data: Pet,
        slice: typing.Sequence[str],
        string: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        data : Pet

        slice : typing.Sequence[str]

        string : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Pet

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.forms.submit_form(
            data=Pet(
                name="name",
            ),
            slice=["slice"],
            string="string",
        )
        """
        _response = self._raw_client.submit_form(data=data, slice=slice, string=string, request_options=request_options)
        return _response.data


class AsyncFormsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFormsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFormsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFormsClient
        """
        return self._raw_client

    async def submit_form(
        self,
        *,
        data: Pet,
        slice: typing.Sequence[str],
        string: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        data : Pet

        slice : typing.Sequence[str]

        string : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Pet

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.forms.submit_form(
                data=Pet(
                    name="name",
                ),
                slice=["slice"],
                string="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_form(
            data=data, slice=slice, string=string, request_options=request_options
        )
        return _response.data
