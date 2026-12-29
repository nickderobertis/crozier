

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.registrations_response import RegistrationsResponse
from .raw_client import AsyncRawSipRegistrationsClient, RawSipRegistrationsClient


OMIT = typing.cast(typing.Any, ...)


class SipRegistrationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSipRegistrationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSipRegistrationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSipRegistrationsClient
        """
        return self._raw_client

    def list_sip_registrations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegistrationsResponse:
        """
        Returns every currently bound AOR contact, with the UDP/TCP/TLS socket on which the binding's REGISTER arrived. Use this list to know which AORs are dialable via the `to` field of POST /v1/legs.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistrationsResponse
            List of bindings

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.sip_registrations.list_sip_registrations()
        """
        _response = self._raw_client.list_sip_registrations(request_options=request_options)
        return _response.data

    def delete_sip_registration(self, aor: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        The AOR must be URL-encoded in the path (for example, `sip:alice@vb.example` is encoded as `sip%3Aalice%40vb.example`). Without query parameters, every Contact under the AOR is removed; with `?contact=<contact-uri>` only that single Contact is removed.

        Parameters
        ----------
        aor : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.sip_registrations.delete_sip_registration(
            aor="aor",
        )
        """
        _response = self._raw_client.delete_sip_registration(aor, request_options=request_options)
        return _response.data

    def challenge_sip_registration_attempt(
        self,
        id: str,
        *,
        realm: str,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        ha1: typing.Optional[str] = OMIT,
        algorithm: typing.Optional[str] = OMIT,
        qop: typing.Optional[typing.Sequence[str]] = OMIT,
        max_expires: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Targets an inbound REGISTER surfaced via the `sip.registration_attempt` event (by its `attempt_id`). Sends a SIP 401 with a `WWW-Authenticate` digest challenge; the UA's credentialed re-REGISTER is verified against the supplied credential and, on success, bound and answered with 200 OK. Provide either `password` or `ha1`. The attempt must still be parked (it auto-accepts after the consult timeout).

        Parameters
        ----------
        id : str
            Leg ID

        realm : str

        username : typing.Optional[str]

        password : typing.Optional[str]

        ha1 : typing.Optional[str]

        algorithm : typing.Optional[str]

        qop : typing.Optional[typing.Sequence[str]]

        max_expires : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.sip_registrations.challenge_sip_registration_attempt(
            id="id",
            realm="realm",
        )
        """
        _response = self._raw_client.challenge_sip_registration_attempt(
            id,
            realm=realm,
            username=username,
            password=password,
            ha1=ha1,
            algorithm=algorithm,
            qop=qop,
            max_expires=max_expires,
            request_options=request_options,
        )
        return _response.data

    def accept_sip_registration_attempt(
        self,
        id: str,
        *,
        max_expires: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Binds the AOR and replies 200 OK for an inbound REGISTER surfaced via the `sip.registration_attempt` event (by its `attempt_id`). Equivalent to letting the consult timeout elapse, but immediate. An optional `max_expires` caps the granted binding TTL.

        Parameters
        ----------
        id : str
            Leg ID

        max_expires : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.sip_registrations.accept_sip_registration_attempt(
            id="id",
        )
        """
        _response = self._raw_client.accept_sip_registration_attempt(
            id, max_expires=max_expires, request_options=request_options
        )
        return _response.data

    def reject_sip_registration_attempt(
        self,
        id: str,
        *,
        code: typing.Optional[int] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Replies with a non-2xx (403 Forbidden by default; override via `code`/`reason`) for an inbound REGISTER surfaced via the `sip.registration_attempt` event (by its `attempt_id`).

        Parameters
        ----------
        id : str
            Leg ID

        code : typing.Optional[int]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.sip_registrations.reject_sip_registration_attempt(
            id="id",
        )
        """
        _response = self._raw_client.reject_sip_registration_attempt(
            id, code=code, reason=reason, request_options=request_options
        )
        return _response.data


class AsyncSipRegistrationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSipRegistrationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSipRegistrationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSipRegistrationsClient
        """
        return self._raw_client

    async def list_sip_registrations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegistrationsResponse:
        """
        Returns every currently bound AOR contact, with the UDP/TCP/TLS socket on which the binding's REGISTER arrived. Use this list to know which AORs are dialable via the `to` field of POST /v1/legs.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistrationsResponse
            List of bindings

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.sip_registrations.list_sip_registrations()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_sip_registrations(request_options=request_options)
        return _response.data

    async def delete_sip_registration(
        self, aor: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        The AOR must be URL-encoded in the path (for example, `sip:alice@vb.example` is encoded as `sip%3Aalice%40vb.example`). Without query parameters, every Contact under the AOR is removed; with `?contact=<contact-uri>` only that single Contact is removed.

        Parameters
        ----------
        aor : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.sip_registrations.delete_sip_registration(
                aor="aor",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_sip_registration(aor, request_options=request_options)
        return _response.data

    async def challenge_sip_registration_attempt(
        self,
        id: str,
        *,
        realm: str,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        ha1: typing.Optional[str] = OMIT,
        algorithm: typing.Optional[str] = OMIT,
        qop: typing.Optional[typing.Sequence[str]] = OMIT,
        max_expires: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Targets an inbound REGISTER surfaced via the `sip.registration_attempt` event (by its `attempt_id`). Sends a SIP 401 with a `WWW-Authenticate` digest challenge; the UA's credentialed re-REGISTER is verified against the supplied credential and, on success, bound and answered with 200 OK. Provide either `password` or `ha1`. The attempt must still be parked (it auto-accepts after the consult timeout).

        Parameters
        ----------
        id : str
            Leg ID

        realm : str

        username : typing.Optional[str]

        password : typing.Optional[str]

        ha1 : typing.Optional[str]

        algorithm : typing.Optional[str]

        qop : typing.Optional[typing.Sequence[str]]

        max_expires : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.sip_registrations.challenge_sip_registration_attempt(
                id="id",
                realm="realm",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.challenge_sip_registration_attempt(
            id,
            realm=realm,
            username=username,
            password=password,
            ha1=ha1,
            algorithm=algorithm,
            qop=qop,
            max_expires=max_expires,
            request_options=request_options,
        )
        return _response.data

    async def accept_sip_registration_attempt(
        self,
        id: str,
        *,
        max_expires: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Binds the AOR and replies 200 OK for an inbound REGISTER surfaced via the `sip.registration_attempt` event (by its `attempt_id`). Equivalent to letting the consult timeout elapse, but immediate. An optional `max_expires` caps the granted binding TTL.

        Parameters
        ----------
        id : str
            Leg ID

        max_expires : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.sip_registrations.accept_sip_registration_attempt(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.accept_sip_registration_attempt(
            id, max_expires=max_expires, request_options=request_options
        )
        return _response.data

    async def reject_sip_registration_attempt(
        self,
        id: str,
        *,
        code: typing.Optional[int] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Replies with a non-2xx (403 Forbidden by default; override via `code`/`reason`) for an inbound REGISTER surfaced via the `sip.registration_attempt` event (by its `attempt_id`).

        Parameters
        ----------
        id : str
            Leg ID

        code : typing.Optional[int]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.sip_registrations.reject_sip_registration_attempt(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reject_sip_registration_attempt(
            id, code=code, reason=reason, request_options=request_options
        )
        return _response.data
