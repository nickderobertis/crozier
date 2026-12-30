

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AnalyticsTopUrls(UniversalBaseModel):
    url: str = pydantic.Field()
    """
    The destination URL
    """

    clicks: float = pydantic.Field()
    """
    The number of clicks from this URL
    """

    leads: float = pydantic.Field()
    """
    The number of leads from this URL
    """

    sales: float = pydantic.Field()
    """
    The number of sales from this URL
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales from this URL, in cents"),
    ]
    """
    The total amount of sales from this URL, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
