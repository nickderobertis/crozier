

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AnalyticsReferers(UniversalBaseModel):
    referer: str = pydantic.Field()
    """
    The name of the referer. If unknown, this will be `(direct)`
    """

    clicks: float = pydantic.Field()
    """
    The number of clicks from this referer
    """

    leads: float = pydantic.Field()
    """
    The number of leads from this referer
    """

    sales: float = pydantic.Field()
    """
    The number of sales from this referer
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales from this referer, in cents"),
    ]
    """
    The total amount of sales from this referer, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
