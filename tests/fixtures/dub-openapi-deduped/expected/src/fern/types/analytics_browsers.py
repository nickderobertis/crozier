

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AnalyticsBrowsers(UniversalBaseModel):
    browser: str = pydantic.Field()
    """
    The name of the browser
    """

    clicks: float = pydantic.Field()
    """
    The number of clicks from this browser
    """

    leads: float = pydantic.Field()
    """
    The number of leads from this browser
    """

    sales: float = pydantic.Field()
    """
    The number of sales from this browser
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales from this browser, in cents"),
    ]
    """
    The total amount of sales from this browser, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
