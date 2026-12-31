

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .norm_expense_input_bucket import NormExpenseInputBucket


class NormExpenseInput(UniversalBaseModel):
    """
    What a caseworker sends to add or patch an expense row (identity + caseworker-writable fields only).
    """

    cost_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="costType"),
        pydantic.Field(alias="costType", description="The cost type"),
    ] = None
    """
    The cost type
    """

    bucket: typing.Optional[NormExpenseInputBucket] = pydantic.Field(default=None)
    """
    Which Lifecare bucket the expense posts to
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
            alias="appliedAmount", description="The amount applied for (ansökt). Honoured on both create and patch."
        ),
    ] = None
    """
    The amount applied for (ansökt). Honoured on both create and patch.
    """

    caseworker_amount: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="caseworkerAmount"),
        pydantic.Field(alias="caseworkerAmount", description="The amount the caseworker decided"),
    ] = None
    """
    The amount the caseworker decided
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free-text note
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
