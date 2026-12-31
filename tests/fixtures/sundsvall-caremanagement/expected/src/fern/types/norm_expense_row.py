

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .norm_expense_row_bucket import NormExpenseRowBucket
from .norm_expense_row_origin import NormExpenseRowOrigin


class NormExpenseRow(UniversalBaseModel):
    """
    One expense row of the calculation draft (applied cost, process vs caseworker amount).
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The row id
    """

    origin: typing.Optional[NormExpenseRowOrigin] = pydantic.Field(default=None)
    """
    Who created the row: the process or a caseworker
    """

    position: typing.Optional[int] = pydantic.Field(default=None)
    """
    Stable 0-based position of the row within its section; assigned on creation and kept across refreshes so the row stays in place
    """

    bucket: typing.Optional[NormExpenseRowBucket] = pydantic.Field(default=None)
    """
    Which Lifecare bucket the expense posts to
    """

    cost_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="costType"),
        pydantic.Field(alias="costType", description="The cost type"),
    ] = None
    """
    The cost type
    """

    other_sub_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="otherSubType"),
        pydantic.Field(alias="otherSubType", description="The other sub-type (when the cost type is 'other')"),
    ] = None
    """
    The other sub-type (when the cost type is 'other')
    """

    specification: typing.Optional[str] = pydantic.Field(default=None)
    """
    The cost specification
    """

    applied_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="appliedAmount"),
        pydantic.Field(
            alias="appliedAmount", description="The amount the citizen applied for (ansökt); editable by a caseworker"
        ),
    ] = None
    """
    The amount the citizen applied for (ansökt); editable by a caseworker
    """

    process_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="processAmount"),
        pydantic.Field(alias="processAmount", description="The amount the rules allowed (the process amount)"),
    ] = None
    """
    The amount the rules allowed (the process amount)
    """

    caseworker_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="caseworkerAmount"),
        pydantic.Field(
            alias="caseworkerAmount",
            description="The amount a caseworker decided; overrides the process amount when set",
        ),
    ] = None
    """
    The amount a caseworker decided; overrides the process amount when set
    """

    effective_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="effectiveAmount"),
        pydantic.Field(
            alias="effectiveAmount",
            description="The amount actually used (caseworker amount when set, otherwise process amount)",
        ),
    ] = None
    """
    The amount actually used (caseworker amount when set, otherwise process amount)
    """

    deleted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the row is soft-deleted (excluded from the calculation, not resurrected by the daily refresh)
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free-text note
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the row was created
    """

    updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the row was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
