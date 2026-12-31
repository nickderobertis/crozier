

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sol_transaction_data_meta_status import SolTransactionDataMetaStatus


class SolTransactionDataMeta(UniversalBaseModel):
    """
    Metadata related to the transaction
    """

    compute_units_consumed: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="computeUnitsConsumed"),
        pydantic.Field(alias="computeUnitsConsumed", description="Number of compute units consumed"),
    ] = None
    """
    Number of compute units consumed
    """

    fee: typing.Optional[int] = pydantic.Field(default=None)
    """
    Transaction fee
    """

    log_messages: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="logMessages"),
        pydantic.Field(alias="logMessages", description="Log messages related to the transaction"),
    ] = None
    """
    Log messages related to the transaction
    """

    post_balances: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="postBalances"),
        pydantic.Field(alias="postBalances", description="Balances after the transaction"),
    ] = None
    """
    Balances after the transaction
    """

    pre_balances: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="preBalances"),
        pydantic.Field(alias="preBalances", description="Balances before the transaction"),
    ] = None
    """
    Balances before the transaction
    """

    status: typing.Optional[SolTransactionDataMetaStatus] = pydantic.Field(default=None)
    """
    Status of the transaction
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
