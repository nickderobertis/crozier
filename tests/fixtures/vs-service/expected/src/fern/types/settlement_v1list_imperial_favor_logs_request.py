

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SettlementV1ListImperialFavorLogsRequest(UniversalBaseModel):
    settlement_id: str
    next_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    (OPTIONAL) 
    """

    admin_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    (OPTIONAL) Filter logs by the admin who performed the operation.
    """

    order_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    (OPTIONAL) Sort order. Format: "field [asc|desc]". Default: "created_at desc".
     Allowed fields: created_at, settlement_id, admin_id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
