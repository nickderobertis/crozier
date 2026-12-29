

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.metadata import Metadata
from ..types.panel_decision import PanelDecision
from ..types.panel_review_status import PanelReviewStatus
from ..types.recommendation import Recommendation
from .raw_client import AsyncRawPmtApiPanelDecisionClient, RawPmtApiPanelDecisionClient


OMIT = typing.cast(typing.Any, ...)


class PmtApiPanelDecisionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPmtApiPanelDecisionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPmtApiPanelDecisionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPmtApiPanelDecisionClient
        """
        return self._raw_client

    def create_panel_decision(
        self,
        *,
        decision_id: str,
        panel_id: str,
        prsl_id: str,
        metadata: typing.Optional[Metadata] = OMIT,
        cycle: typing.Optional[str] = OMIT,
        score: typing.Optional[float] = OMIT,
        rank: typing.Optional[int] = OMIT,
        recommendation: typing.Optional[Recommendation] = OMIT,
        status: typing.Optional[PanelReviewStatus] = OMIT,
        excluded_from_decision: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Create a new panel decision for proposals in a panel.

        Persists the panel decision in the underlying data store.

        Returns:
            str: The identifier (id) of the created panel decision.

        Parameters
        ----------
        decision_id : str

        panel_id : str

        prsl_id : str

        metadata : typing.Optional[Metadata]
            The metadata of this Panel Decision.

        cycle : typing.Optional[str]

        score : typing.Optional[float]

        rank : typing.Optional[int]

        recommendation : typing.Optional[Recommendation]

        status : typing.Optional[PanelReviewStatus]

        excluded_from_decision : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            request_id="YOUR_REQUEST_ID",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.pmt_api_panel_decision.create_panel_decision(
            decision_id="decision_id",
            panel_id="panel_id",
            prsl_id="prsl_id",
        )
        """
        _response = self._raw_client.create_panel_decision(
            decision_id=decision_id,
            panel_id=panel_id,
            prsl_id=prsl_id,
            metadata=metadata,
            cycle=cycle,
            score=score,
            rank=rank,
            recommendation=recommendation,
            status=status,
            excluded_from_decision=excluded_from_decision,
            request_options=request_options,
        )
        return _response.data

    def get_panel_decision(
        self, decision_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PanelDecision:
        """
        Retrieves a decision for a panel from the ODA based on the decision_id.

        Returns:
            PanelDecision: The created panel decision, validated against the schema.
            This includes the metadata such as `created_by`, and `created_on`.

        Parameters
        ----------
        decision_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PanelDecision
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            request_id="YOUR_REQUEST_ID",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.pmt_api_panel_decision.get_panel_decision(
            decision_id="decision_id",
        )
        """
        _response = self._raw_client.get_panel_decision(decision_id, request_options=request_options)
        return _response.data

    def update_panel_decision(
        self,
        decision_id_: str,
        *,
        decision_id: str,
        panel_id: str,
        prsl_id: str,
        metadata: typing.Optional[Metadata] = OMIT,
        cycle: typing.Optional[str] = OMIT,
        score: typing.Optional[float] = OMIT,
        rank: typing.Optional[int] = OMIT,
        recommendation: typing.Optional[Recommendation] = OMIT,
        status: typing.Optional[PanelReviewStatus] = OMIT,
        excluded_from_decision: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PanelDecision:
        """
        Updates a decision in the ODA.

        Parameters
        ----------
        decision_id_ : str

        decision_id : str

        panel_id : str

        prsl_id : str

        metadata : typing.Optional[Metadata]
            The metadata of this Panel Decision.

        cycle : typing.Optional[str]

        score : typing.Optional[float]

        rank : typing.Optional[int]

        recommendation : typing.Optional[Recommendation]

        status : typing.Optional[PanelReviewStatus]

        excluded_from_decision : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PanelDecision
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            request_id="YOUR_REQUEST_ID",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.pmt_api_panel_decision.update_panel_decision(
            decision_id_="decision_id",
            decision_id="decision_id",
            panel_id="panel_id",
            prsl_id="prsl_id",
        )
        """
        _response = self._raw_client.update_panel_decision(
            decision_id_,
            decision_id=decision_id,
            panel_id=panel_id,
            prsl_id=prsl_id,
            metadata=metadata,
            cycle=cycle,
            score=score,
            rank=rank,
            recommendation=recommendation,
            status=status,
            excluded_from_decision=excluded_from_decision,
            request_options=request_options,
        )
        return _response.data

    def get_panel_decisions_for_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PanelDecision]:
        """
        Retrieves the latest panel Decision for all proposals from the
        ODA, if available

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PanelDecision]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            request_id="YOUR_REQUEST_ID",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.pmt_api_panel_decision.get_panel_decisions_for_user()
        """
        _response = self._raw_client.get_panel_decisions_for_user(request_options=request_options)
        return _response.data


class AsyncPmtApiPanelDecisionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPmtApiPanelDecisionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPmtApiPanelDecisionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPmtApiPanelDecisionClient
        """
        return self._raw_client

    async def create_panel_decision(
        self,
        *,
        decision_id: str,
        panel_id: str,
        prsl_id: str,
        metadata: typing.Optional[Metadata] = OMIT,
        cycle: typing.Optional[str] = OMIT,
        score: typing.Optional[float] = OMIT,
        rank: typing.Optional[int] = OMIT,
        recommendation: typing.Optional[Recommendation] = OMIT,
        status: typing.Optional[PanelReviewStatus] = OMIT,
        excluded_from_decision: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Create a new panel decision for proposals in a panel.

        Persists the panel decision in the underlying data store.

        Returns:
            str: The identifier (id) of the created panel decision.

        Parameters
        ----------
        decision_id : str

        panel_id : str

        prsl_id : str

        metadata : typing.Optional[Metadata]
            The metadata of this Panel Decision.

        cycle : typing.Optional[str]

        score : typing.Optional[float]

        rank : typing.Optional[int]

        recommendation : typing.Optional[Recommendation]

        status : typing.Optional[PanelReviewStatus]

        excluded_from_decision : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            request_id="YOUR_REQUEST_ID",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.pmt_api_panel_decision.create_panel_decision(
                decision_id="decision_id",
                panel_id="panel_id",
                prsl_id="prsl_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_panel_decision(
            decision_id=decision_id,
            panel_id=panel_id,
            prsl_id=prsl_id,
            metadata=metadata,
            cycle=cycle,
            score=score,
            rank=rank,
            recommendation=recommendation,
            status=status,
            excluded_from_decision=excluded_from_decision,
            request_options=request_options,
        )
        return _response.data

    async def get_panel_decision(
        self, decision_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PanelDecision:
        """
        Retrieves a decision for a panel from the ODA based on the decision_id.

        Returns:
            PanelDecision: The created panel decision, validated against the schema.
            This includes the metadata such as `created_by`, and `created_on`.

        Parameters
        ----------
        decision_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PanelDecision
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            request_id="YOUR_REQUEST_ID",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.pmt_api_panel_decision.get_panel_decision(
                decision_id="decision_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_panel_decision(decision_id, request_options=request_options)
        return _response.data

    async def update_panel_decision(
        self,
        decision_id_: str,
        *,
        decision_id: str,
        panel_id: str,
        prsl_id: str,
        metadata: typing.Optional[Metadata] = OMIT,
        cycle: typing.Optional[str] = OMIT,
        score: typing.Optional[float] = OMIT,
        rank: typing.Optional[int] = OMIT,
        recommendation: typing.Optional[Recommendation] = OMIT,
        status: typing.Optional[PanelReviewStatus] = OMIT,
        excluded_from_decision: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PanelDecision:
        """
        Updates a decision in the ODA.

        Parameters
        ----------
        decision_id_ : str

        decision_id : str

        panel_id : str

        prsl_id : str

        metadata : typing.Optional[Metadata]
            The metadata of this Panel Decision.

        cycle : typing.Optional[str]

        score : typing.Optional[float]

        rank : typing.Optional[int]

        recommendation : typing.Optional[Recommendation]

        status : typing.Optional[PanelReviewStatus]

        excluded_from_decision : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PanelDecision
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            request_id="YOUR_REQUEST_ID",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.pmt_api_panel_decision.update_panel_decision(
                decision_id_="decision_id",
                decision_id="decision_id",
                panel_id="panel_id",
                prsl_id="prsl_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_panel_decision(
            decision_id_,
            decision_id=decision_id,
            panel_id=panel_id,
            prsl_id=prsl_id,
            metadata=metadata,
            cycle=cycle,
            score=score,
            rank=rank,
            recommendation=recommendation,
            status=status,
            excluded_from_decision=excluded_from_decision,
            request_options=request_options,
        )
        return _response.data

    async def get_panel_decisions_for_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PanelDecision]:
        """
        Retrieves the latest panel Decision for all proposals from the
        ODA, if available

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PanelDecision]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            request_id="YOUR_REQUEST_ID",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.pmt_api_panel_decision.get_panel_decisions_for_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_panel_decisions_for_user(request_options=request_options)
        return _response.data
