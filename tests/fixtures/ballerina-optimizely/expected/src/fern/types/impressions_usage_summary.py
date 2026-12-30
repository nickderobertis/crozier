

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ImpressionsUsageSummary(UniversalBaseModel):
    allowance: int = pydantic.Field()
    """
    Total allowance purchased for the account.
    """

    end_date: dt.date = pydantic.Field()
    """
    Current subscription end date.
    """

    last_update_date: dt.date = pydantic.Field()
    """
    Last impressions usage updated date.
    """

    start_date: dt.date = pydantic.Field()
    """
    Current subscription start date.
    """

    usage: int = pydantic.Field()
    """
    Usage for the account.
    """

    usage_percentage: float = pydantic.Field()
    """
    Utilised usage percentage.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
