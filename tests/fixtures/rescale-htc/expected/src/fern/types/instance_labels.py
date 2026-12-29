

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class InstanceLabels(UniversalBaseModel):
    csp: typing.Optional[str] = None
    priority: typing.Optional[str] = None
    instance_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="instanceType"), pydantic.Field(alias="instanceType")
    ] = None
    instance_architecture: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="instanceArchitecture"), pydantic.Field(alias="instanceArchitecture")
    ] = None
    account_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId")
    ] = None
    region: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
