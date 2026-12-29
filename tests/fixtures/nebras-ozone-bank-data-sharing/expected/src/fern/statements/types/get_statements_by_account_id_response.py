

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.ae_statements import AeStatements
from .get_statements_by_account_id_response_meta import GetStatementsByAccountIdResponseMeta


class GetStatementsByAccountIdResponse(UniversalBaseModel):
    data: typing.Optional[AeStatements] = None
    meta: typing.Optional[GetStatementsByAccountIdResponseMeta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
