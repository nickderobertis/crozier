

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ThrottlePolicy(UniversalBaseModel):
    description: typing.Optional[str] = None
    display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ] = None
    is_deployed: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isDeployed"), pydantic.Field(alias="isDeployed")
    ] = None
    policy_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="policyId"), pydantic.Field(alias="policyId")
    ] = None
    policy_name: typing_extensions.Annotated[str, FieldMetadata(alias="policyName"), pydantic.Field(alias="policyName")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
