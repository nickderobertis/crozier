

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .scb_kpi_response_base_year import ScbKpiResponseBaseYear


class ScbKpiResponse(UniversalBaseModel):
    """
    SCB KPI lookup response
    """

    base_year: typing_extensions.Annotated[
        ScbKpiResponseBaseYear,
        FieldMetadata(alias="baseYear"),
        pydantic.Field(alias="baseYear", description="KPI base year"),
    ]
    """
    KPI base year
    """

    period: str = pydantic.Field()
    """
    Period (year-month) the KPI value applies to
    """

    value: float = pydantic.Field()
    """
    KPI value, rounded to two decimals
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
