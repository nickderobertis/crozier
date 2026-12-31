

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PortfolioAssetUploadResponseData(UniversalBaseModel):
    asset_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="assetId"), pydantic.Field(alias="assetId")
    ] = None
    upload_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="uploadUrl"),
        pydantic.Field(
            alias="uploadUrl",
            description="Presigned Cloudflare R2 PUT URL. Upload the file directly to this URL with a matching Content-Type/Content-Length.",
        ),
    ] = None
    """
    Presigned Cloudflare R2 PUT URL. Upload the file directly to this URL with a matching Content-Type/Content-Length.
    """

    expires_in_seconds: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="expiresInSeconds"), pydantic.Field(alias="expiresInSeconds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
