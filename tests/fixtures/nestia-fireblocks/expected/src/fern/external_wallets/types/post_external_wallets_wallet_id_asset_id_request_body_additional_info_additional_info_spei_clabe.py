

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfoSpeiClabe(UniversalBaseModel):
    spei_clabe: typing_extensions.Annotated[str, FieldMetadata(alias="speiClabe"), pydantic.Field(alias="speiClabe")]
    spei_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="speiName"), pydantic.Field(alias="speiName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
