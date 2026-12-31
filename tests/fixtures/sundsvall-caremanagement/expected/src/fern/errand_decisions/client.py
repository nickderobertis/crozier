

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.decision import Decision
from .raw_client import AsyncRawErrandDecisionsClient, RawErrandDecisionsClient


OMIT = typing.cast(typing.Any, ...)


class ErrandDecisionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawErrandDecisionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawErrandDecisionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawErrandDecisionsClient
        """
        return self._raw_client

    def read_decisions(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Decision]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Decision]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_decisions.read_decisions(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.read_decisions(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    def create_decision(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        decision_type: typing.Optional[str] = OMIT,
        value: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        amount: typing.Optional[float] = OMIT,
        decision_message: typing.Optional[str] = OMIT,
        decision_date: typing.Optional[dt.date] = OMIT,
        period_from: typing.Optional[dt.date] = OMIT,
        period_to: typing.Optional[dt.date] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        id : typing.Optional[str]
            Unique identifier

        decision_type : typing.Optional[str]
            Decision category. Free-form string; conventionally `RECOMMENDATION` for DMN-produced suggestions and `PAYMENT` for caseworker APPROVE/REJECT decisions, but namespaces are encouraged to define their own.

        value : typing.Optional[str]
            Decision value. For binary outcomes use `APPROVED`/`REJECTED`; for richer outputs (e.g. a calculated amount) use the value itself or a short label.

        description : typing.Optional[str]
            Optional human-readable description or motivation for the decision

        amount : typing.Optional[float]
            Optional decision amount, in SEK. For a financial-assistance decision this is the granted amount (0 for a rejection); for a recommendation it is the recommended amount when the pipeline has computed one.

        decision_message : typing.Optional[str]
            Optional decision message communicated to the applicant — the free-text justification shown on the decision letter, kept separate from the internal `description`.

        decision_date : typing.Optional[dt.date]
            Optional date the decision applies (the caseworker-chosen decision date), distinct from the server-assigned `created` audit timestamp.

        period_from : typing.Optional[dt.date]
            Optional start of the period the decision covers (the month applied for, for a financial-assistance decision).

        period_to : typing.Optional[dt.date]
            Optional end of the period the decision covers.

        created_by : typing.Optional[str]
            Identifier of the actor that produced the decision. Use the caseworker userId for human decisions or a system identifier (e.g. `operaton`, `dmn-engine`) for automated ones.

        created : typing.Optional[dt.datetime]
            Timestamp the decision was recorded (server-assigned)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_decisions.create_decision(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.create_decision(
            municipality_id,
            namespace,
            errand_id,
            id=id,
            decision_type=decision_type,
            value=value,
            description=description,
            amount=amount,
            decision_message=decision_message,
            decision_date=decision_date,
            period_from=period_from,
            period_to=period_to,
            created_by=created_by,
            created=created,
            request_options=request_options,
        )
        return _response.data

    def read_decision(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        decision_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Decision:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        decision_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Decision
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_decisions.read_decision(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
            decision_id="decisionId",
        )
        """
        _response = self._raw_client.read_decision(
            municipality_id, namespace, errand_id, decision_id, request_options=request_options
        )
        return _response.data

    def delete_decision(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        decision_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        decision_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_decisions.delete_decision(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
            decision_id="decisionId",
        )
        """
        _response = self._raw_client.delete_decision(
            municipality_id, namespace, errand_id, decision_id, request_options=request_options
        )
        return _response.data


class AsyncErrandDecisionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawErrandDecisionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawErrandDecisionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawErrandDecisionsClient
        """
        return self._raw_client

    async def read_decisions(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Decision]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Decision]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errand_decisions.read_decisions(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_decisions(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    async def create_decision(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        decision_type: typing.Optional[str] = OMIT,
        value: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        amount: typing.Optional[float] = OMIT,
        decision_message: typing.Optional[str] = OMIT,
        decision_date: typing.Optional[dt.date] = OMIT,
        period_from: typing.Optional[dt.date] = OMIT,
        period_to: typing.Optional[dt.date] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        id : typing.Optional[str]
            Unique identifier

        decision_type : typing.Optional[str]
            Decision category. Free-form string; conventionally `RECOMMENDATION` for DMN-produced suggestions and `PAYMENT` for caseworker APPROVE/REJECT decisions, but namespaces are encouraged to define their own.

        value : typing.Optional[str]
            Decision value. For binary outcomes use `APPROVED`/`REJECTED`; for richer outputs (e.g. a calculated amount) use the value itself or a short label.

        description : typing.Optional[str]
            Optional human-readable description or motivation for the decision

        amount : typing.Optional[float]
            Optional decision amount, in SEK. For a financial-assistance decision this is the granted amount (0 for a rejection); for a recommendation it is the recommended amount when the pipeline has computed one.

        decision_message : typing.Optional[str]
            Optional decision message communicated to the applicant — the free-text justification shown on the decision letter, kept separate from the internal `description`.

        decision_date : typing.Optional[dt.date]
            Optional date the decision applies (the caseworker-chosen decision date), distinct from the server-assigned `created` audit timestamp.

        period_from : typing.Optional[dt.date]
            Optional start of the period the decision covers (the month applied for, for a financial-assistance decision).

        period_to : typing.Optional[dt.date]
            Optional end of the period the decision covers.

        created_by : typing.Optional[str]
            Identifier of the actor that produced the decision. Use the caseworker userId for human decisions or a system identifier (e.g. `operaton`, `dmn-engine`) for automated ones.

        created : typing.Optional[dt.datetime]
            Timestamp the decision was recorded (server-assigned)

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
            await client.errand_decisions.create_decision(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_decision(
            municipality_id,
            namespace,
            errand_id,
            id=id,
            decision_type=decision_type,
            value=value,
            description=description,
            amount=amount,
            decision_message=decision_message,
            decision_date=decision_date,
            period_from=period_from,
            period_to=period_to,
            created_by=created_by,
            created=created,
            request_options=request_options,
        )
        return _response.data

    async def read_decision(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        decision_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Decision:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        decision_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Decision
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errand_decisions.read_decision(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
                decision_id="decisionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_decision(
            municipality_id, namespace, errand_id, decision_id, request_options=request_options
        )
        return _response.data

    async def delete_decision(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        decision_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        decision_id : str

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
            await client.errand_decisions.delete_decision(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
                decision_id="decisionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_decision(
            municipality_id, namespace, errand_id, decision_id, request_options=request_options
        )
        return _response.data
