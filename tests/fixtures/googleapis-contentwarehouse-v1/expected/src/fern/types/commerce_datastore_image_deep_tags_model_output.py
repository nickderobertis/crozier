

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .commerce_datastore_deep_tag import CommerceDatastoreDeepTag


class CommerceDatastoreImageDeepTagsModelOutput(UniversalBaseModel):
    background_type: typing_extensions.Annotated[
        typing.Optional[CommerceDatastoreDeepTag],
        FieldMetadata(alias="backgroundType"),
        pydantic.Field(alias="backgroundType"),
    ] = None
    collage: typing.Optional[CommerceDatastoreDeepTag] = None
    cropping: typing.Optional[CommerceDatastoreDeepTag] = pydantic.Field(default=None)
    """
    We are looking to deploy a model for the Ads team to identify images with bad cropping. The model will be for Ads only and we will not populate the cropping field in CDS.
    """

    model_type: typing_extensions.Annotated[
        typing.Optional[CommerceDatastoreDeepTag], FieldMetadata(alias="modelType"), pydantic.Field(alias="modelType")
    ] = None
    nfs: typing.Optional[CommerceDatastoreDeepTag] = pydantic.Field(default=None)
    """
    Tag corresponds to the shopping non-family safe (nfs) image signal.
    """

    object_count: typing_extensions.Annotated[
        typing.Optional[CommerceDatastoreDeepTag],
        FieldMetadata(alias="objectCount"),
        pydantic.Field(alias="objectCount"),
    ] = None
    overlay: typing.Optional[CommerceDatastoreDeepTag] = pydantic.Field(default=None)
    """
    Tag corresponding to unwanted text overlay (watermarks, logos, promotional elements, artifacts, etc).
    """

    selfie: typing.Optional[CommerceDatastoreDeepTag] = None
    text_overlay: typing_extensions.Annotated[
        typing.Optional[typing.List[CommerceDatastoreDeepTag]],
        FieldMetadata(alias="textOverlay"),
        pydantic.Field(
            alias="textOverlay",
            description="Tag corresponding to the text overlay classifier (watermarks, logos, promotional elements, artifacts, etc).",
        ),
    ] = None
    """
    Tag corresponding to the text overlay classifier (watermarks, logos, promotional elements, artifacts, etc).
    """

    version: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
