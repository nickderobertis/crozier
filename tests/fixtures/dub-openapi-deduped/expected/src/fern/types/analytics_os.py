

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AnalyticsOs(UniversalBaseModel):
    os: str = pydantic.Field()
    """
    The name of the OS
    """

    clicks: float = pydantic.Field()
    """
    The number of clicks from this OS
    """

    leads: float = pydantic.Field()
    """
    The number of leads from this OS
    """

    sales: float = pydantic.Field()
    """
    The number of sales from this OS
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales from this OS, in cents"),
    ]
    """
    The total amount of sales from this OS, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
