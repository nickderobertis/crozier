

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.form import Form
from ..types.submission import Submission
from .raw_client import AsyncRawZapierClient, RawZapierClient


OMIT = typing.cast(typing.Any, ...)


class ZapierClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawZapierClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawZapierClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawZapierClient
        """
        return self._raw_client

    def validate_api_key(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        This endpoint is used by Zapier to test the validity of the API key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.zapier.validate_api_key()
        """
        _response = self._raw_client.validate_api_key(request_options=request_options)
        return _response.data

    def list_forms(
        self, *, workspace_id: float, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Form]:
        """
        Retrieve a list of forms available in a specific workspace.

        Parameters
        ----------
        workspace_id : float
            The ID of the workspace for which to list forms

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Form]
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.zapier.list_forms(
            workspace_id=1.1,
        )
        """
        _response = self._raw_client.list_forms(workspace_id=workspace_id, request_options=request_options)
        return _response.data

    def new_submission_trigger(
        self, *, hook_url: str, form_id: float, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint is used to set up a webhook for new form submissions.

        Parameters
        ----------
        hook_url : str
            The URL provided by Zapier to send the submission data

        form_id : float
            The ID of the form for which to trigger the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.zapier.new_submission_trigger(
            hook_url="hookUrl",
            form_id=1.1,
        )
        """
        _response = self._raw_client.new_submission_trigger(
            hook_url=hook_url, form_id=form_id, request_options=request_options
        )
        return _response.data

    def unsubscribe_webhook(
        self, *, hook_url: str, form_id: float, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint is used to unsubscribe from the webhook.

        Parameters
        ----------
        hook_url : str
            The URL provided by Zapier to stop sending the submission data

        form_id : float
            The ID of the form for which to unsubscribe the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.zapier.unsubscribe_webhook(
            hook_url="hookUrl",
            form_id=1.1,
        )
        """
        _response = self._raw_client.unsubscribe_webhook(
            hook_url=hook_url, form_id=form_id, request_options=request_options
        )
        return _response.data

    def sample_submission_polling(
        self, *, form_id: float, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Submission]:
        """
        Retrieves the most recent submissions for a specified form.

        Parameters
        ----------
        form_id : float
            The ID of the form to retrieve submissions for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Submission]
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.zapier.sample_submission_polling(
            form_id=1.1,
        )
        """
        _response = self._raw_client.sample_submission_polling(form_id=form_id, request_options=request_options)
        return _response.data

    def get_users_user_id(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.zapier.get_users_user_id(
            user_id="userId",
        )
        """
        _response = self._raw_client.get_users_user_id(user_id, request_options=request_options)
        return _response.data


class AsyncZapierClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawZapierClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawZapierClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawZapierClient
        """
        return self._raw_client

    async def validate_api_key(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        This endpoint is used by Zapier to test the validity of the API key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.zapier.validate_api_key()


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_api_key(request_options=request_options)
        return _response.data

    async def list_forms(
        self, *, workspace_id: float, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Form]:
        """
        Retrieve a list of forms available in a specific workspace.

        Parameters
        ----------
        workspace_id : float
            The ID of the workspace for which to list forms

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Form]
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.zapier.list_forms(
                workspace_id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_forms(workspace_id=workspace_id, request_options=request_options)
        return _response.data

    async def new_submission_trigger(
        self, *, hook_url: str, form_id: float, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint is used to set up a webhook for new form submissions.

        Parameters
        ----------
        hook_url : str
            The URL provided by Zapier to send the submission data

        form_id : float
            The ID of the form for which to trigger the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.zapier.new_submission_trigger(
                hook_url="hookUrl",
                form_id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.new_submission_trigger(
            hook_url=hook_url, form_id=form_id, request_options=request_options
        )
        return _response.data

    async def unsubscribe_webhook(
        self, *, hook_url: str, form_id: float, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        This endpoint is used to unsubscribe from the webhook.

        Parameters
        ----------
        hook_url : str
            The URL provided by Zapier to stop sending the submission data

        form_id : float
            The ID of the form for which to unsubscribe the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.zapier.unsubscribe_webhook(
                hook_url="hookUrl",
                form_id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unsubscribe_webhook(
            hook_url=hook_url, form_id=form_id, request_options=request_options
        )
        return _response.data

    async def sample_submission_polling(
        self, *, form_id: float, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Submission]:
        """
        Retrieves the most recent submissions for a specified form.

        Parameters
        ----------
        form_id : float
            The ID of the form to retrieve submissions for

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Submission]
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.zapier.sample_submission_polling(
                form_id=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sample_submission_polling(form_id=form_id, request_options=request_options)
        return _response.data

    async def get_users_user_id(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.zapier.get_users_user_id(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_users_user_id(user_id, request_options=request_options)
        return _response.data
