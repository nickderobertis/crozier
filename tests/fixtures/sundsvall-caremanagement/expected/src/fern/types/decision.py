

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Decision(UniversalBaseModel):
    """
    Decision recorded against an errand. Both system-generated decisions (e.g. a DMN-evaluated recommendation produced by a BPMN process) and human decisions (e.g. a caseworker approving a payment) are stored here, distinguished by `decisionType`. The list on the errand grows over time and is the audit trail of every decision made on the case.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier
    """

    decision_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="decisionType"),
        pydantic.Field(
            alias="decisionType",
            description="Decision category. Free-form string; conventionally `RECOMMENDATION` for DMN-produced suggestions and `PAYMENT` for caseworker APPROVE/REJECT decisions, but namespaces are encouraged to define their own.",
        ),
    ] = None
    """
    Decision category. Free-form string; conventionally `RECOMMENDATION` for DMN-produced suggestions and `PAYMENT` for caseworker APPROVE/REJECT decisions, but namespaces are encouraged to define their own.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    Decision value. For binary outcomes use `APPROVED`/`REJECTED`; for richer outputs (e.g. a calculated amount) use the value itself or a short label.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional human-readable description or motivation for the decision
    """

    amount: typing.Optional[float] = pydantic.Field(default=None)
    """
    Optional decision amount, in SEK. For a financial-assistance decision this is the granted amount (0 for a rejection); for a recommendation it is the recommended amount when the pipeline has computed one.
    """

    decision_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="decisionMessage"),
        pydantic.Field(
            alias="decisionMessage",
            description="Optional decision message communicated to the applicant — the free-text justification shown on the decision letter, kept separate from the internal `description`.",
        ),
    ] = None
    """
    Optional decision message communicated to the applicant — the free-text justification shown on the decision letter, kept separate from the internal `description`.
    """

    decision_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="decisionDate"),
        pydantic.Field(
            alias="decisionDate",
            description="Optional date the decision applies (the caseworker-chosen decision date), distinct from the server-assigned `created` audit timestamp.",
        ),
    ] = None
    """
    Optional date the decision applies (the caseworker-chosen decision date), distinct from the server-assigned `created` audit timestamp.
    """

    period_from: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="periodFrom"),
        pydantic.Field(
            alias="periodFrom",
            description="Optional start of the period the decision covers (the month applied for, for a financial-assistance decision).",
        ),
    ] = None
    """
    Optional start of the period the decision covers (the month applied for, for a financial-assistance decision).
    """

    period_to: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="periodTo"),
        pydantic.Field(alias="periodTo", description="Optional end of the period the decision covers."),
    ] = None
    """
    Optional end of the period the decision covers.
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(
            alias="createdBy",
            description="Identifier of the actor that produced the decision. Use the caseworker userId for human decisions or a system identifier (e.g. `operaton`, `dmn-engine`) for automated ones.",
        ),
    ] = None
    """
    Identifier of the actor that produced the decision. Use the caseworker userId for human decisions or a system identifier (e.g. `operaton`, `dmn-engine`) for automated ones.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp the decision was recorded (server-assigned)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
