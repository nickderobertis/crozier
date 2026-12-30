

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AnalyticsCount(UniversalBaseModel):
    clicks: float = pydantic.Field()
    """
    The total number of clicks
    """

    leads: float = pydantic.Field()
    """
    The total number of leads
    """

    sales: float = pydantic.Field()
    """
    The total number of sales
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales, in cents"),
    ]
    """
    The total amount of sales, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
