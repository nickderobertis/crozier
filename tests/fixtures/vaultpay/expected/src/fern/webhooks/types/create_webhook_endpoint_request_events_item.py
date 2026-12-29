

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateWebhookEndpointRequestEventsItem(enum.StrEnum):
    CHARGE_CREATED = "charge.created"
    CHARGE_SUCCEEDED = "charge.succeeded"
    CHARGE_FAILED = "charge.failed"
    CHARGE_DISPUTED = "charge.disputed"
    CHARGE_REFUNDED = "charge.refunded"
    REFUND_CREATED = "refund.created"
    REFUND_SUCCEEDED = "refund.succeeded"
    REFUND_FAILED = "refund.failed"
    CUSTOMER_CREATED = "customer.created"
    CUSTOMER_UPDATED = "customer.updated"
    PAYMENT_METHOD_ATTACHED = "payment_method.attached"
    PAYMENT_METHOD_DETACHED = "payment_method.detached"
    DISPUTE_CREATED = "dispute.created"
    DISPUTE_UPDATED = "dispute.updated"
    DISPUTE_CLOSED = "dispute.closed"

    def visit(
        self,
        charge_created: typing.Callable[[], T_Result],
        charge_succeeded: typing.Callable[[], T_Result],
        charge_failed: typing.Callable[[], T_Result],
        charge_disputed: typing.Callable[[], T_Result],
        charge_refunded: typing.Callable[[], T_Result],
        refund_created: typing.Callable[[], T_Result],
        refund_succeeded: typing.Callable[[], T_Result],
        refund_failed: typing.Callable[[], T_Result],
        customer_created: typing.Callable[[], T_Result],
        customer_updated: typing.Callable[[], T_Result],
        payment_method_attached: typing.Callable[[], T_Result],
        payment_method_detached: typing.Callable[[], T_Result],
        dispute_created: typing.Callable[[], T_Result],
        dispute_updated: typing.Callable[[], T_Result],
        dispute_closed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateWebhookEndpointRequestEventsItem.CHARGE_CREATED:
            return charge_created()
        if self is CreateWebhookEndpointRequestEventsItem.CHARGE_SUCCEEDED:
            return charge_succeeded()
        if self is CreateWebhookEndpointRequestEventsItem.CHARGE_FAILED:
            return charge_failed()
        if self is CreateWebhookEndpointRequestEventsItem.CHARGE_DISPUTED:
            return charge_disputed()
        if self is CreateWebhookEndpointRequestEventsItem.CHARGE_REFUNDED:
            return charge_refunded()
        if self is CreateWebhookEndpointRequestEventsItem.REFUND_CREATED:
            return refund_created()
        if self is CreateWebhookEndpointRequestEventsItem.REFUND_SUCCEEDED:
            return refund_succeeded()
        if self is CreateWebhookEndpointRequestEventsItem.REFUND_FAILED:
            return refund_failed()
        if self is CreateWebhookEndpointRequestEventsItem.CUSTOMER_CREATED:
            return customer_created()
        if self is CreateWebhookEndpointRequestEventsItem.CUSTOMER_UPDATED:
            return customer_updated()
        if self is CreateWebhookEndpointRequestEventsItem.PAYMENT_METHOD_ATTACHED:
            return payment_method_attached()
        if self is CreateWebhookEndpointRequestEventsItem.PAYMENT_METHOD_DETACHED:
            return payment_method_detached()
        if self is CreateWebhookEndpointRequestEventsItem.DISPUTE_CREATED:
            return dispute_created()
        if self is CreateWebhookEndpointRequestEventsItem.DISPUTE_UPDATED:
            return dispute_updated()
        if self is CreateWebhookEndpointRequestEventsItem.DISPUTE_CLOSED:
            return dispute_closed()
