

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .preview_assets_model import PreviewAssetsModel
from .social_link_model import SocialLinkModel


class Asset(UniversalBaseModel):
    """
    Representation of an asset.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier of the asset.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the asset.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description of the asset.
    """

    asset_type_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="assetTypeId"),
        pydantic.Field(alias="assetTypeId", description="The type that the asset belongs to."),
    ] = None
    """
    The type that the asset belongs to.
    """

    social_links: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Optional[SocialLinkModel]]],
        FieldMetadata(alias="socialLinks"),
        pydantic.Field(alias="socialLinks", description="The social links associated with the asset."),
    ] = None
    """
    The social links associated with the asset.
    """

    preview_assets: typing_extensions.Annotated[
        typing.Optional[PreviewAssetsModel],
        FieldMetadata(alias="previewAssets"),
        pydantic.Field(alias="previewAssets", description="The asset's preview asset ids grouped by asset type."),
    ] = None
    """
    The asset's preview asset ids grouped by asset type.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="The time the asset was created."),
    ] = None
    """
    The time the asset was created.
    """

    update_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updateTime"),
        pydantic.Field(alias="updateTime", description="The time the asset was last updated."),
    ] = None
    """
    The time the asset was last updated.
    """

    category_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="categoryPath"),
        pydantic.Field(
            alias="categoryPath", description='Category Path of the asset, if it exists.\r\ne.g. "3d__characters"'
        ),
    ] = None
    """
    Category Path of the asset, if it exists.
    e.g. "3d__characters"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
