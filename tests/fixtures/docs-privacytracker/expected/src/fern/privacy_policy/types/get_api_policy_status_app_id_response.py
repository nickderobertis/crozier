

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_policy_status_app_id_response_status import GetApiPolicyStatusAppIdResponseStatus


class GetApiPolicyStatusAppIdResponse(UniversalBaseModel):
    status: typing.Optional[GetApiPolicyStatusAppIdResponseStatus] = None
    last_updated_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lastUpdatedAt"), pydantic.Field(alias="lastUpdatedAt")
    ] = None
    policy_hash: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="policyHash"), pydantic.Field(alias="policyHash")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
