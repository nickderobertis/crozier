

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.label_map import LabelMap
from ..types.receipt import Receipt
from .raw_client import AsyncRawFormsClient, RawFormsClient
from .types.issue_grant_request import IssueGrantRequest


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

    def issue_grant(
        self, *, request: IssueGrantRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : IssueGrantRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern.forms import IssueGrantRequestCode

        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.forms.issue_grant(
            request=IssueGrantRequestCode(
                flow="code_flow",
                code="lamp-42",
            ),
        )
        """
        _response = self._raw_client.issue_grant(request=request, request_options=request_options)
        return _response.data

    def send_open_form(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.forms.send_open_form(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.send_open_form(request=request, request_options=request_options)
        return _response.data

    def send_shelf_form(
        self,
        shelf: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Receipt:
        """
        Parameters
        ----------
        shelf : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.forms.send_shelf_form(
            shelf="shelf",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.send_shelf_form(shelf, request=request, request_options=request_options)
        return _response.data

    def send_optional_form(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.forms.send_optional_form(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.send_optional_form(request=request, request_options=request_options)
        return _response.data

    def send_typed_form(
        self, *, request: typing.Dict[str, str], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Dict[str, str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.forms.send_typed_form(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.send_typed_form(request=request, request_options=request_options)
        return _response.data

    def send_labelled_form(
        self, *, request: LabelMap, request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : LabelMap

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.forms.send_labelled_form(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.send_labelled_form(request=request, request_options=request_options)
        return _response.data

    def send_bare_form(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.forms.send_bare_form(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.send_bare_form(request=request, request_options=request_options)
        return _response.data

    def send_untyped_form(
        self, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.forms.send_untyped_form(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.send_untyped_form(request=request, request_options=request_options)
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

    async def issue_grant(
        self, *, request: IssueGrantRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : IssueGrantRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern.forms import IssueGrantRequestCode

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.forms.issue_grant(
                request=IssueGrantRequestCode(
                    flow="code_flow",
                    code="lamp-42",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_grant(request=request, request_options=request_options)
        return _response.data

    async def send_open_form(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.forms.send_open_form(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_open_form(request=request, request_options=request_options)
        return _response.data

    async def send_shelf_form(
        self,
        shelf: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Receipt:
        """
        Parameters
        ----------
        shelf : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.forms.send_shelf_form(
                shelf="shelf",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_shelf_form(shelf, request=request, request_options=request_options)
        return _response.data

    async def send_optional_form(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.forms.send_optional_form(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_optional_form(request=request, request_options=request_options)
        return _response.data

    async def send_typed_form(
        self, *, request: typing.Dict[str, str], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Dict[str, str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.forms.send_typed_form(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_typed_form(request=request, request_options=request_options)
        return _response.data

    async def send_labelled_form(
        self, *, request: LabelMap, request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : LabelMap

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.forms.send_labelled_form(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_labelled_form(request=request, request_options=request_options)
        return _response.data

    async def send_bare_form(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.forms.send_bare_form(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_bare_form(request=request, request_options=request_options)
        return _response.data

    async def send_untyped_form(
        self, *, request: typing.Any, request_options: typing.Optional[RequestOptions] = None
    ) -> Receipt:
        """
        Parameters
        ----------
        request : typing.Any

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Receipt
            Done.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.forms.send_untyped_form(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_untyped_form(request=request, request_options=request_options)
        return _response.data
