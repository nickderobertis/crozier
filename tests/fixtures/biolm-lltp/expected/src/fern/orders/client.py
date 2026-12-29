

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.biosecurity_block import BiosecurityBlock
from ..types.cancel_ack import CancelAck
from ..types.fulfillment_ack import FulfillmentAck
from ..types.fulfillment_envelope_message_type import FulfillmentEnvelopeMessageType
from ..types.lineage import Lineage
from ..types.lltp_version import LltpVersion
from ..types.message_id import MessageId
from ..types.order_envelope_message_type import OrderEnvelopeMessageType
from ..types.order_id import OrderId
from ..types.order_status_response import OrderStatusResponse
from ..types.order_summary import OrderSummary
from ..types.participant import Participant
from ..types.requirement_id import RequirementId
from ..types.requirement_instance import RequirementInstance
from ..types.service_id import ServiceId
from ..types.timestamp import Timestamp
from .raw_client import AsyncRawOrdersClient, RawOrdersClient


OMIT = typing.cast(typing.Any, ...)


class OrdersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOrdersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOrdersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOrdersClient
        """
        return self._raw_client

    def submit_order(
        self,
        *,
        message_type: OrderEnvelopeMessageType,
        service_id: ServiceId,
        requirements: typing.Sequence[RequirementInstance],
        payload: typing.Dict[str, typing.Any],
        lltp_version: LltpVersion,
        message_id: MessageId,
        order_id: OrderId,
        timestamp: Timestamp,
        sender: Participant,
        recipient: Participant,
        biosecurity: BiosecurityBlock,
        lineage: Lineage,
        signature: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrderSummary:
        """
        Parameters
        ----------
        message_type : OrderEnvelopeMessageType

        service_id : ServiceId

        requirements : typing.Sequence[RequirementInstance]

        payload : typing.Dict[str, typing.Any]

        lltp_version : LltpVersion

        message_id : MessageId

        order_id : OrderId

        timestamp : Timestamp

        sender : Participant

        recipient : Participant

        biosecurity : BiosecurityBlock

        lineage : Lineage

        signature : typing.Optional[str]
            Detached JWS signature over canonicalized envelope (MUST for ORDER and RESULT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderSummary
            Order accepted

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
            OrderEnvelopeMessageType,
            Participant,
            ParticipantRole,
            RequirementInstance,
            RequirementStatus,
            RequirementType,
        )

        client = FernApi()
        client.orders.submit_order(
            lltp_version=LltpVersion.ZERO1,
            message_type=OrderEnvelopeMessageType.ORDER,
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
            service_id="service_id",
            requirements=[
                RequirementInstance(
                    requirement_id="requirement_id",
                    type=RequirementType.DATA,
                    assigned_to=AssignedTo.REQUESTER,
                    status=RequirementStatus.AWAITING,
                )
            ],
            payload={"key": "value"},
        )
        """
        _response = self._raw_client.submit_order(
            message_type=message_type,
            service_id=service_id,
            requirements=requirements,
            payload=payload,
            lltp_version=lltp_version,
            message_id=message_id,
            order_id=order_id,
            timestamp=timestamp,
            sender=sender,
            recipient=recipient,
            biosecurity=biosecurity,
            lineage=lineage,
            signature=signature,
            request_options=request_options,
        )
        return _response.data

    def get_order(self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> OrderSummary:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderSummary
            Order record

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.orders.get_order(
            order_id="order_id",
        )
        """
        _response = self._raw_client.get_order(order_id, request_options=request_options)
        return _response.data

    def get_order_status(
        self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrderStatusResponse:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderStatusResponse
            Current order status

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.orders.get_order_status(
            order_id="order_id",
        )
        """
        _response = self._raw_client.get_order_status(order_id, request_options=request_options)
        return _response.data

    def fulfill_requirement(
        self,
        order_id_path_param: str,
        requirement_id_path_param: str,
        *,
        message_type: FulfillmentEnvelopeMessageType,
        requirement_id: RequirementId,
        payload: typing.Dict[str, typing.Any],
        lltp_version: LltpVersion,
        message_id: MessageId,
        order_id: OrderId,
        timestamp: Timestamp,
        sender: Participant,
        recipient: Participant,
        biosecurity: BiosecurityBlock,
        lineage: Lineage,
        signature: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FulfillmentAck:
        """
        Parameters
        ----------
        order_id_path_param : str

        requirement_id_path_param : str

        message_type : FulfillmentEnvelopeMessageType

        requirement_id : RequirementId

        payload : typing.Dict[str, typing.Any]

        lltp_version : LltpVersion

        message_id : MessageId

        order_id : OrderId

        timestamp : Timestamp

        sender : Participant

        recipient : Participant

        biosecurity : BiosecurityBlock

        lineage : Lineage

        signature : typing.Optional[str]
            Detached JWS signature over canonicalized envelope (MUST for ORDER and RESULT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FulfillmentAck
            Fulfillment accepted

        Examples
        --------
        import datetime

        from fern import (
            BiosecurityAttestation,
            BiosecurityBlock,
            BiosecurityStatus,
            FernApi,
            FulfillmentEnvelopeMessageType,
            Lineage,
            LltpVersion,
            Participant,
            ParticipantRole,
        )

        client = FernApi()
        client.orders.fulfill_requirement(
            order_id_path_param="order_id",
            requirement_id_path_param="requirement_id",
            lltp_version=LltpVersion.ZERO1,
            message_type=FulfillmentEnvelopeMessageType.FULFILLMENT,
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
            requirement_id="requirement_id",
            payload={"key": "value"},
        )
        """
        _response = self._raw_client.fulfill_requirement(
            order_id_path_param,
            requirement_id_path_param,
            message_type=message_type,
            requirement_id=requirement_id,
            payload=payload,
            lltp_version=lltp_version,
            message_id=message_id,
            order_id=order_id,
            timestamp=timestamp,
            sender=sender,
            recipient=recipient,
            biosecurity=biosecurity,
            lineage=lineage,
            signature=signature,
            request_options=request_options,
        )
        return _response.data

    def cancel_order(self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> CancelAck:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelAck
            Cancellation processed

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.orders.cancel_order(
            order_id="order_id",
        )
        """
        _response = self._raw_client.cancel_order(order_id, request_options=request_options)
        return _response.data


class AsyncOrdersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOrdersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOrdersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOrdersClient
        """
        return self._raw_client

    async def submit_order(
        self,
        *,
        message_type: OrderEnvelopeMessageType,
        service_id: ServiceId,
        requirements: typing.Sequence[RequirementInstance],
        payload: typing.Dict[str, typing.Any],
        lltp_version: LltpVersion,
        message_id: MessageId,
        order_id: OrderId,
        timestamp: Timestamp,
        sender: Participant,
        recipient: Participant,
        biosecurity: BiosecurityBlock,
        lineage: Lineage,
        signature: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrderSummary:
        """
        Parameters
        ----------
        message_type : OrderEnvelopeMessageType

        service_id : ServiceId

        requirements : typing.Sequence[RequirementInstance]

        payload : typing.Dict[str, typing.Any]

        lltp_version : LltpVersion

        message_id : MessageId

        order_id : OrderId

        timestamp : Timestamp

        sender : Participant

        recipient : Participant

        biosecurity : BiosecurityBlock

        lineage : Lineage

        signature : typing.Optional[str]
            Detached JWS signature over canonicalized envelope (MUST for ORDER and RESULT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderSummary
            Order accepted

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
            OrderEnvelopeMessageType,
            Participant,
            ParticipantRole,
            RequirementInstance,
            RequirementStatus,
            RequirementType,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.orders.submit_order(
                lltp_version=LltpVersion.ZERO1,
                message_type=OrderEnvelopeMessageType.ORDER,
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
                service_id="service_id",
                requirements=[
                    RequirementInstance(
                        requirement_id="requirement_id",
                        type=RequirementType.DATA,
                        assigned_to=AssignedTo.REQUESTER,
                        status=RequirementStatus.AWAITING,
                    )
                ],
                payload={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_order(
            message_type=message_type,
            service_id=service_id,
            requirements=requirements,
            payload=payload,
            lltp_version=lltp_version,
            message_id=message_id,
            order_id=order_id,
            timestamp=timestamp,
            sender=sender,
            recipient=recipient,
            biosecurity=biosecurity,
            lineage=lineage,
            signature=signature,
            request_options=request_options,
        )
        return _response.data

    async def get_order(
        self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrderSummary:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderSummary
            Order record

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.orders.get_order(
                order_id="order_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_order(order_id, request_options=request_options)
        return _response.data

    async def get_order_status(
        self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrderStatusResponse:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderStatusResponse
            Current order status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.orders.get_order_status(
                order_id="order_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_order_status(order_id, request_options=request_options)
        return _response.data

    async def fulfill_requirement(
        self,
        order_id_path_param: str,
        requirement_id_path_param: str,
        *,
        message_type: FulfillmentEnvelopeMessageType,
        requirement_id: RequirementId,
        payload: typing.Dict[str, typing.Any],
        lltp_version: LltpVersion,
        message_id: MessageId,
        order_id: OrderId,
        timestamp: Timestamp,
        sender: Participant,
        recipient: Participant,
        biosecurity: BiosecurityBlock,
        lineage: Lineage,
        signature: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FulfillmentAck:
        """
        Parameters
        ----------
        order_id_path_param : str

        requirement_id_path_param : str

        message_type : FulfillmentEnvelopeMessageType

        requirement_id : RequirementId

        payload : typing.Dict[str, typing.Any]

        lltp_version : LltpVersion

        message_id : MessageId

        order_id : OrderId

        timestamp : Timestamp

        sender : Participant

        recipient : Participant

        biosecurity : BiosecurityBlock

        lineage : Lineage

        signature : typing.Optional[str]
            Detached JWS signature over canonicalized envelope (MUST for ORDER and RESULT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FulfillmentAck
            Fulfillment accepted

        Examples
        --------
        import asyncio
        import datetime

        from fern import (
            AsyncFernApi,
            BiosecurityAttestation,
            BiosecurityBlock,
            BiosecurityStatus,
            FulfillmentEnvelopeMessageType,
            Lineage,
            LltpVersion,
            Participant,
            ParticipantRole,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.orders.fulfill_requirement(
                order_id_path_param="order_id",
                requirement_id_path_param="requirement_id",
                lltp_version=LltpVersion.ZERO1,
                message_type=FulfillmentEnvelopeMessageType.FULFILLMENT,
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
                requirement_id="requirement_id",
                payload={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.fulfill_requirement(
            order_id_path_param,
            requirement_id_path_param,
            message_type=message_type,
            requirement_id=requirement_id,
            payload=payload,
            lltp_version=lltp_version,
            message_id=message_id,
            order_id=order_id,
            timestamp=timestamp,
            sender=sender,
            recipient=recipient,
            biosecurity=biosecurity,
            lineage=lineage,
            signature=signature,
            request_options=request_options,
        )
        return _response.data

    async def cancel_order(
        self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelAck:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelAck
            Cancellation processed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.orders.cancel_order(
                order_id="order_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_order(order_id, request_options=request_options)
        return _response.data
