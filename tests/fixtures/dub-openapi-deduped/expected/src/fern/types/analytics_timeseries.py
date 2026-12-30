

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AnalyticsTimeseries(UniversalBaseModel):
    start: str = pydantic.Field()
    """
    The starting timestamp of the interval
    """

    clicks: float = pydantic.Field()
    """
    The number of clicks in the interval
    """

    leads: float = pydantic.Field()
    """
    The number of leads in the interval
    """

    sales: float = pydantic.Field()
    """
    The number of sales in the interval
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales in the interval, in cents"),
    ]
    """
    The total amount of sales in the interval, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
