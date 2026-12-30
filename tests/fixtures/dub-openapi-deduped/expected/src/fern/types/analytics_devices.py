

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AnalyticsDevices(UniversalBaseModel):
    device: str = pydantic.Field()
    """
    The name of the device
    """

    clicks: float = pydantic.Field()
    """
    The number of clicks from this device
    """

    leads: float = pydantic.Field()
    """
    The number of leads from this device
    """

    sales: float = pydantic.Field()
    """
    The number of sales from this device
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales from this device, in cents"),
    ]
    """
    The total amount of sales from this device, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
