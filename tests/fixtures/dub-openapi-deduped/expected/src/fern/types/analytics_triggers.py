

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .analytics_triggers_trigger import AnalyticsTriggersTrigger


class AnalyticsTriggers(UniversalBaseModel):
    trigger: AnalyticsTriggersTrigger = pydantic.Field()
    """
    The type of trigger method: link click or QR scan
    """

    clicks: float = pydantic.Field()
    """
    The number of clicks from this trigger method
    """

    leads: float = pydantic.Field()
    """
    The number of leads from this trigger method
    """

    sales: float = pydantic.Field()
    """
    The number of sales from this trigger method
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(alias="saleAmount", description="The total amount of sales from this trigger method, in cents"),
    ]
    """
    The total amount of sales from this trigger method, in cents
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
