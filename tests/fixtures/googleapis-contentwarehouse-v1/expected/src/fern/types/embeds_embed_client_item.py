

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .embeds_deep_link_data import EmbedsDeepLinkData
from .embeds_embed_client_item_type_item import EmbedsEmbedClientItemTypeItem
from .embeds_provenance import EmbedsProvenance
from .embeds_transient_data import EmbedsTransientData


class EmbedsEmbedClientItem(UniversalBaseModel):
    """
    Represents an embedded object in an update. This is a wrapper class that can contain a single specific item proto in an extension field. Think of it as a base class like `Message` in Java. Each item proto must declare that it extends this proto: message ExampleObject { option (item_type) = EXAMPLE_OBJECT; extend EmbedClientItem { optional ExampleObject example_object = ; } } See go/es-embeds for details.
    """

    canonical_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalId"),
        pydantic.Field(
            alias="canonicalId",
            description='The canonical ID of the embed. If absent, the canonical ID is equal to the ID; if present, then the canonical ID represents an "equivalence class" of embeds which really refer to the same object. (For example, the URLs http://www.foo.com/ and http://foo.com/ refer to the same object) This field may be updated periodically by background processes.',
        ),
    ] = None
    """
    The canonical ID of the embed. If absent, the canonical ID is equal to the ID; if present, then the canonical ID represents an "equivalence class" of embeds which really refer to the same object. (For example, the URLs http://www.foo.com/ and http://foo.com/ refer to the same object) This field may be updated periodically by background processes.
    """

    deep_link_data: typing_extensions.Annotated[
        typing.Optional[EmbedsDeepLinkData],
        FieldMetadata(alias="deepLinkData"),
        pydantic.Field(
            alias="deepLinkData",
            description="Deep-linking data to take the user to the right place in a mobile app. This is only used for preview and attribution. Links that are specific to a given embed type should live on that specific embed's proto by using Link. See http://goto.google.com/mariana-design.",
        ),
    ] = None
    """
    Deep-linking data to take the user to the right place in a mobile app. This is only used for preview and attribution. Links that are specific to a given embed type should live on that specific embed's proto by using Link. See http://goto.google.com/mariana-design.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the embed. This corresponds to the schema.org ID, as represented in the ItemScope.id field.
    """

    provenance: typing.Optional[EmbedsProvenance] = pydantic.Field(default=None)
    """
    The provenance of the embed, populated when the embed originated from a web fetch. The provenance captures information about the web page the embed had originated, like the URL that was retrieved and the retrieved URL's canonical form. This is useful in the case where the URL shared by the URL redirects (e.g., in the case of a shortened URL).
    """

    render_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="renderId"),
        pydantic.Field(
            alias="renderId",
            description="The ID used to identify the embed during rendering. This field will match ID, if set, otherwise it will be the ID of the parent activity. This field is only populated on the server for client use and is not persisted to storage.",
        ),
    ] = None
    """
    The ID used to identify the embed during rendering. This field will match ID, if set, otherwise it will be the ID of the parent activity. This field is only populated on the server for client use and is not persisted to storage.
    """

    signature: typing.Optional[str] = pydantic.Field(default=None)
    """
    Signature of the embed, used for verification.
    """

    transient_data: typing_extensions.Annotated[
        typing.Optional[EmbedsTransientData],
        FieldMetadata(alias="transientData"),
        pydantic.Field(
            alias="transientData", description="Transient generic data that will not be saved on the server."
        ),
    ] = None
    """
    Transient generic data that will not be saved on the server.
    """

    type: typing.Optional[typing.List[EmbedsEmbedClientItemTypeItem]] = pydantic.Field(default=None)
    """
    The first value in `type` determines which extension field will be set. When creating an EmbedClientItem, you only need to set the first (primary) type in this field. When the server receives the item, it will populate the full type list using the parent annotations in the ItemType enum.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
