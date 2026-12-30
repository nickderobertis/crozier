

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient
from .types.receive_webhook_request import ReceiveWebhookRequest


OMIT = typing.cast(typing.Any, ...)


class WebhooksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWebhooksClient
        """
        return self._raw_client

    def receive_webhook(
        self, *, request: ReceiveWebhookRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Receives STATUS and RESULT deltas from lab providers. Webhook
        authentication via `X-LLTP-Signature` header is proposed in SEP-0001
        and is not required in v0.1.

        Parameters
        ----------
        request : ReceiveWebhookRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import (
            AssignedTo,
            BiosecurityAttestation,
            BiosecurityBlock,
            BiosecurityStatus,
            FernApi,
            Lineage,
            LltpVersion,
            Participant,
            ParticipantRole,
            RequirementInstance,
            RequirementStatus,
            RequirementType,
            StatusEnvelope,
            StatusEnvelopeMessageType,
        )

        client = FernApi()
        client.webhooks.receive_webhook(
            request=StatusEnvelope(
                lltp_version=LltpVersion.ZERO1,
                message_type=StatusEnvelopeMessageType.STATUS,
                message_id="message_id",
                order_id="order_id",
                timestamp=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                sender=Participant(
                    id="id",
                    role=ParticipantRole.DESIGN_PROVIDER,
                ),
                recipient=Participant(
                    id="id",
                    role=ParticipantRole.DESIGN_PROVIDER,
                ),
                biosecurity=BiosecurityBlock(
                    attestations=[
                        BiosecurityAttestation(
                            hop=1,
                            screened_by="screened_by",
                            status=BiosecurityStatus.CLEARED,
                            token="token",
                            screened_at=datetime.datetime.fromisoformat(
                                "2024-01-15 09:30:00+00:00",
                            ),
                        )
                    ],
                ),
                lineage=Lineage(
                    root_order_id="root_order_id",
                    parent_order_id="parent_order_id",
                    depth=1,
                    chain=["chain"],
                ),
                requirements=[
                    RequirementInstance(
                        requirement_id="requirement_id",
                        type=RequirementType.DATA,
                        assigned_to=AssignedTo.REQUESTER,
                        status=RequirementStatus.AWAITING,
                    )
                ],
            ),
        )
        """
        _response = self._raw_client.receive_webhook(request=request, request_options=request_options)
        return _response.data


class AsyncWebhooksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWebhooksClient
        """
        return self._raw_client

    async def receive_webhook(
        self, *, request: ReceiveWebhookRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Receives STATUS and RESULT deltas from lab providers. Webhook
        authentication via `X-LLTP-Signature` header is proposed in SEP-0001
        and is not required in v0.1.

        Parameters
        ----------
        request : ReceiveWebhookRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import (
            AssignedTo,
            AsyncFernApi,
            BiosecurityAttestation,
            BiosecurityBlock,
            BiosecurityStatus,
            Lineage,
            LltpVersion,
            Participant,
            ParticipantRole,
            RequirementInstance,
            RequirementStatus,
            RequirementType,
            StatusEnvelope,
            StatusEnvelopeMessageType,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.webhooks.receive_webhook(
                request=StatusEnvelope(
                    lltp_version=LltpVersion.ZERO1,
                    message_type=StatusEnvelopeMessageType.STATUS,
                    message_id="message_id",
                    order_id="order_id",
                    timestamp=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    sender=Participant(
                        id="id",
                        role=ParticipantRole.DESIGN_PROVIDER,
                    ),
                    recipient=Participant(
                        id="id",
                        role=ParticipantRole.DESIGN_PROVIDER,
                    ),
                    biosecurity=BiosecurityBlock(
                        attestations=[
                            BiosecurityAttestation(
                                hop=1,
                                screened_by="screened_by",
                                status=BiosecurityStatus.CLEARED,
                                token="token",
                                screened_at=datetime.datetime.fromisoformat(
                                    "2024-01-15 09:30:00+00:00",
                                ),
                            )
                        ],
                    ),
                    lineage=Lineage(
                        root_order_id="root_order_id",
                        parent_order_id="parent_order_id",
                        depth=1,
                        chain=["chain"],
                    ),
                    requirements=[
                        RequirementInstance(
                            requirement_id="requirement_id",
                            type=RequirementType.DATA,
                            assigned_to=AssignedTo.REQUESTER,
                            status=RequirementStatus.AWAITING,
                        )
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.receive_webhook(request=request, request_options=request_options)
        return _response.data
