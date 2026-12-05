

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .costs_result_amount import CostsResultAmount


class CostsResult(UniversalBaseModel):
    """
    The aggregated costs details of the specific time bucket.
    """

    amount: typing.Optional[CostsResultAmount] = pydantic.Field(default=None)
    """
    The monetary value in its associated currency.
    """

    line_item: typing.Optional[str] = pydantic.Field(default=None)
    """
    When `group_by=line_item`, this field provides the line item of the grouped costs result.
    """

    project_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    When `group_by=project_id`, this field provides the project ID of the grouped costs result.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
