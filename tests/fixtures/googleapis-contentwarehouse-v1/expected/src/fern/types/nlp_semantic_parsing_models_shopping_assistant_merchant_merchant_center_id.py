

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsShoppingAssistantMerchantMerchantCenterId(UniversalBaseModel):
    """
    Note: A merchant may have multiple merchant center ids, and each one can have multiple purposes. The existing fields merchant_id, local_merchant_id fields are not enough to capture this. Instead we will have a repeated field name mcid with this structure.
    """

    id: typing.Optional[str] = None
    is_gsx: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isGsx"), pydantic.Field(alias="isGsx")
    ] = None
    is_local: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isLocal"), pydantic.Field(alias="isLocal")
    ] = None
    is_pla: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isPla"), pydantic.Field(alias="isPla")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
