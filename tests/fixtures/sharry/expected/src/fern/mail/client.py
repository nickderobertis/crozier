

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.basic_result import BasicResult
from ..types.mail_template import MailTemplate
from .raw_client import AsyncRawMailClient, RawMailClient


OMIT = typing.cast(typing.Any, ...)


class MailClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMailClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMailClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMailClient
        """
        return self._raw_client

    def alias_mail_notify_id_post(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        After uploading some files via an alias page, the client can
        request to notify the owner via e-mail that an upload just
        finished.

        The corresponding user must have an e-mail address in their
        account and the mail feautre must be enabled in the config
        file.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.mail.alias_mail_notify_id_post(
            id="id",
        )
        """
        _response = self._raw_client.alias_mail_notify_id_post(id, request_options=request_options)
        return _response.data

    def sec_mail_template_share_id_get(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MailTemplate:
        """
        To send a link to a published share via e-mail, templates can
        be specified in the configuration file. The server can then
        insert the required data (like the cryptic url), so the user
        is freed from copy-pasting things.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailTemplate
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.mail.sec_mail_template_share_id_get(
            id="id",
        )
        """
        _response = self._raw_client.sec_mail_template_share_id_get(id, request_options=request_options)
        return _response.data

    def sec_mail_template_alias_aid_get(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MailTemplate:
        """
        To send a link to an alias page via e-mail, templates can be
        specified in the configuration file. The server can then
        insert the required data (like the cryptic url), so the user
        is freed from copy-pasting things.

        Parameters
        ----------
        aid : str
            The alias identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailTemplate
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.mail.sec_mail_template_alias_aid_get(
            aid="aid",
        )
        """
        _response = self._raw_client.sec_mail_template_alias_aid_get(aid, request_options=request_options)
        return _response.data

    def sec_mail_send_post(
        self,
        *,
        recipients: typing.Sequence[str],
        subject: str,
        body: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BasicResult:
        """
        This will send the given e-mail as is to the specified
        recipients. This will only work, if the server enabled the
        mail feature.

        Parameters
        ----------
        recipients : typing.Sequence[str]

        subject : str

        body : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.mail.sec_mail_send_post(
            recipients=["recipients"],
            subject="subject",
            body="body",
        )
        """
        _response = self._raw_client.sec_mail_send_post(
            recipients=recipients, subject=subject, body=body, request_options=request_options
        )
        return _response.data


class AsyncMailClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMailClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMailClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMailClient
        """
        return self._raw_client

    async def alias_mail_notify_id_post(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        After uploading some files via an alias page, the client can
        request to notify the owner via e-mail that an upload just
        finished.

        The corresponding user must have an e-mail address in their
        account and the mail feautre must be enabled in the config
        file.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.mail.alias_mail_notify_id_post(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.alias_mail_notify_id_post(id, request_options=request_options)
        return _response.data

    async def sec_mail_template_share_id_get(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MailTemplate:
        """
        To send a link to a published share via e-mail, templates can
        be specified in the configuration file. The server can then
        insert the required data (like the cryptic url), so the user
        is freed from copy-pasting things.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailTemplate
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.mail.sec_mail_template_share_id_get(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_mail_template_share_id_get(id, request_options=request_options)
        return _response.data

    async def sec_mail_template_alias_aid_get(
        self, aid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MailTemplate:
        """
        To send a link to an alias page via e-mail, templates can be
        specified in the configuration file. The server can then
        insert the required data (like the cryptic url), so the user
        is freed from copy-pasting things.

        Parameters
        ----------
        aid : str
            The alias identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MailTemplate
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.mail.sec_mail_template_alias_aid_get(
                aid="aid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_mail_template_alias_aid_get(aid, request_options=request_options)
        return _response.data

    async def sec_mail_send_post(
        self,
        *,
        recipients: typing.Sequence[str],
        subject: str,
        body: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BasicResult:
        """
        This will send the given e-mail as is to the specified
        recipients. This will only work, if the server enabled the
        mail feature.

        Parameters
        ----------
        recipients : typing.Sequence[str]

        subject : str

        body : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.mail.sec_mail_send_post(
                recipients=["recipients"],
                subject="subject",
                body="body",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_mail_send_post(
            recipients=recipients, subject=subject, body=body, request_options=request_options
        )
        return _response.data
