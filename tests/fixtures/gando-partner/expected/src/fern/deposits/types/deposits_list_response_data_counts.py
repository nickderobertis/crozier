

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class DepositsListResponseDataCounts(UniversalBaseModel):
    """
    Present only when `include_counts=true` and `account_id` is set
    """

    total: int = pydantic.Field()
    """
    Total deposits for the filtered account
    """

    by_status: typing_extensions.Annotated[
        typing.Dict[str, int],
        FieldMetadata(alias="byStatus"),
        pydantic.Field(alias="byStatus", description="Deposit count keyed by status"),
    ]
    """
    Deposit count keyed by status
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
