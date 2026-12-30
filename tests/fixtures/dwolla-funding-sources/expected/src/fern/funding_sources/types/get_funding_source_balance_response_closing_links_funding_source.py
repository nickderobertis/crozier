

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetFundingSourceBalanceResponseClosingLinksFundingSource(UniversalBaseModel):
    href: typing.Optional[str] = None
    type: typing.Optional[str] = None
    resource_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="resource-type"), pydantic.Field(alias="resource-type")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
