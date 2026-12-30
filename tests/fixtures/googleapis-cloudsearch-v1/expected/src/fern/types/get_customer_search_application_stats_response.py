

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .customer_search_application_stats import CustomerSearchApplicationStats


class GetCustomerSearchApplicationStatsResponse(UniversalBaseModel):
    """
    Response format for search application stats for a customer.
    """

    average_search_application_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="averageSearchApplicationCount"),
        pydantic.Field(
            alias="averageSearchApplicationCount",
            description="Average search application count for the given date range.",
        ),
    ] = None
    """
    Average search application count for the given date range.
    """

    stats: typing.Optional[typing.List[CustomerSearchApplicationStats]] = pydantic.Field(default=None)
    """
    Search application stats by date.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
