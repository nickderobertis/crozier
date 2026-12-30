

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.link_geo_targeting import LinkGeoTargeting
from .bulk_create_links_request_item_tag_ids import BulkCreateLinksRequestItemTagIds
from .bulk_create_links_request_item_tag_names import BulkCreateLinksRequestItemTagNames


class BulkCreateLinksRequestItem(UniversalBaseModel):
    url: str = pydantic.Field()
    """
    The destination URL of the short link.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    The short link slug. If not provided, a random 7-character slug will be generated.
    """

    external_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalId"),
        pydantic.Field(
            alias="externalId",
            description="This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.",
        ),
    ] = None
    """
    This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.
    """

    prefix: typing.Optional[str] = pydantic.Field(default=None)
    """
    The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.
    """

    track_conversion: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="trackConversion"),
        pydantic.Field(alias="trackConversion", description="Whether to track conversions for the short link."),
    ] = None
    """
    Whether to track conversions for the short link.
    """

    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the short link is archived.
    """

    public_stats: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="publicStats"),
        pydantic.Field(
            alias="publicStats",
            description="Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.",
        ),
    ] = None
    """
    Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.
    """

    tag_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tagId"),
        pydantic.Field(
            alias="tagId",
            description="The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.",
        ),
    ] = None
    """
    The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.
    """

    tag_ids: typing_extensions.Annotated[
        typing.Optional[BulkCreateLinksRequestItemTagIds],
        FieldMetadata(alias="tagIds"),
        pydantic.Field(alias="tagIds", description="The unique IDs of the tags assigned to the short link."),
    ] = None
    """
    The unique IDs of the tags assigned to the short link.
    """

    tag_names: typing_extensions.Annotated[
        typing.Optional[BulkCreateLinksRequestItemTagNames],
        FieldMetadata(alias="tagNames"),
        pydantic.Field(
            alias="tagNames", description="The unique name of the tags assigned to the short link (case insensitive)."
        ),
    ] = None
    """
    The unique name of the tags assigned to the short link (case insensitive).
    """

    comments: typing.Optional[str] = pydantic.Field(default=None)
    """
    The comments for the short link.
    """

    expires_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expiresAt"),
        pydantic.Field(alias="expiresAt", description="The date and time when the short link will expire at."),
    ] = None
    """
    The date and time when the short link will expire at.
    """

    expired_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expiredUrl"),
        pydantic.Field(alias="expiredUrl", description="The URL to redirect to when the short link has expired."),
    ] = None
    """
    The URL to redirect to when the short link has expired.
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    The password required to access the destination URL of the short link.
    """

    proxy: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the short link uses Custom Social Media Cards feature.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    """

    image: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    """

    video: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    """

    rewrite: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the short link uses link cloaking.
    """

    ios: typing.Optional[str] = pydantic.Field(default=None)
    """
    The iOS destination URL for the short link for iOS device targeting.
    """

    android: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Android destination URL for the short link for Android device targeting.
    """

    geo: typing.Optional[LinkGeoTargeting] = None
    do_index: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="doIndex"),
        pydantic.Field(
            alias="doIndex",
            description="Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex",
        ),
    ] = None
    """
    Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex
    """

    utm_source: typing.Optional[str] = pydantic.Field(default=None)
    """
    The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.
    """

    utm_medium: typing.Optional[str] = pydantic.Field(default=None)
    """
    The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.
    """

    utm_campaign: typing.Optional[str] = pydantic.Field(default=None)
    """
    The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.
    """

    utm_term: typing.Optional[str] = pydantic.Field(default=None)
    """
    The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.
    """

    utm_content: typing.Optional[str] = pydantic.Field(default=None)
    """
    The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.
    """

    ref: typing.Optional[str] = pydantic.Field(default=None)
    """
    The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.
    """

    program_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="programId"),
        pydantic.Field(alias="programId", description="The ID of the program the short link is associated with."),
    ] = None
    """
    The ID of the program the short link is associated with.
    """

    webhook_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="webhookIds"),
        pydantic.Field(
            alias="webhookIds",
            description="An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.",
        ),
    ] = None
    """
    An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
