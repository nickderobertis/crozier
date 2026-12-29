

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.applied_agent import AppliedAgent
from .raw_client import AsyncRawAgentsClient, RawAgentsClient


class AgentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAgentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAgentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAgentsClient
        """
        return self._raw_client

    def apply_managed_agent(
        self,
        id: str,
        *,
        latere_time_zone: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AppliedAgent:
        """
        Makes the caller's copy of the managed agent `id` exist in the context the token names and carry the live version, then answers it. The copy is an agent of the Agents API named `id`, which a product then starts sessions of with `POST /v1/agents/sessions` and `"agent": id`. A missing copy is created, and a copy the platform manages is brought to the live version; an agent of that name the caller made themselves is never changed. The platform applies the copy with the caller's own token, so the Agents API decides it as the caller. A session keeps the version it started with. In the caller's personal context the apply also gives the person, once, the Always on item Tidy memory, which tidies their memory at night in the time zone `Latere-Time-Zone` names; a person who deletes it is not given it again. The body is empty.

        Parameters
        ----------
        id : str
            The managed agent's id, which is also the copy's name, such as `latere-chat`.

        latere_time_zone : typing.Optional[str]
            The person's time zone, an IANA name such as `Europe/Berlin`, which the Always on items Latere gives them run in. Absent, or a name that is not one, is UTC. An item given in UTC because the call that gave it named no zone moves to the zone a later call names, unless the person changed it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppliedAgent
            The copy, at the live version.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.agents.apply_managed_agent(
            id="id",
            latere_time_zone="Europe/Berlin",
        )
        """
        _response = self._raw_client.apply_managed_agent(
            id, latere_time_zone=latere_time_zone, request_options=request_options
        )
        return _response.data


class AsyncAgentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAgentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAgentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAgentsClient
        """
        return self._raw_client

    async def apply_managed_agent(
        self,
        id: str,
        *,
        latere_time_zone: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AppliedAgent:
        """
        Makes the caller's copy of the managed agent `id` exist in the context the token names and carry the live version, then answers it. The copy is an agent of the Agents API named `id`, which a product then starts sessions of with `POST /v1/agents/sessions` and `"agent": id`. A missing copy is created, and a copy the platform manages is brought to the live version; an agent of that name the caller made themselves is never changed. The platform applies the copy with the caller's own token, so the Agents API decides it as the caller. A session keeps the version it started with. In the caller's personal context the apply also gives the person, once, the Always on item Tidy memory, which tidies their memory at night in the time zone `Latere-Time-Zone` names; a person who deletes it is not given it again. The body is empty.

        Parameters
        ----------
        id : str
            The managed agent's id, which is also the copy's name, such as `latere-chat`.

        latere_time_zone : typing.Optional[str]
            The person's time zone, an IANA name such as `Europe/Berlin`, which the Always on items Latere gives them run in. Absent, or a name that is not one, is UTC. An item given in UTC because the call that gave it named no zone moves to the zone a later call names, unless the person changed it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AppliedAgent
            The copy, at the live version.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.agents.apply_managed_agent(
                id="id",
                latere_time_zone="Europe/Berlin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_managed_agent(
            id, latere_time_zone=latere_time_zone, request_options=request_options
        )
        return _response.data
