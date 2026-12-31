

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .link_schema_geo import LinkSchemaGeo
from .tag_schema import TagSchema


class LinkSchema(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The unique ID of the short link.
    """

    domain: str = pydantic.Field()
    """
    The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).
    """

    key: str = pydantic.Field()
    """
    The short link slug. If not provided, a random 7-character slug will be generated.
    """

    url: str = pydantic.Field()
    """
    The destination URL of the short link.
    """

    track_conversion: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="trackConversion"),
        pydantic.Field(alias="trackConversion", description="[BETA] Whether to track conversions for the short link."),
    ]
    """
    [BETA] Whether to track conversions for the short link.
    """

    external_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalId"),
        pydantic.Field(
            alias="externalId",
            description="This is the ID of the link in your database that is unique across your workspace. If set, it can be used to identify the link in future API requests. Must be prefixed with 'ext_' when passed as a query parameter.",
        ),
    ] = None
    """
    This is the ID of the link in your database that is unique across your workspace. If set, it can be used to identify the link in future API requests. Must be prefixed with 'ext_' when passed as a query parameter.
    """

    archived: bool = pydantic.Field()
    """
    Whether the short link is archived.
    """

    expires_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expiresAt"),
        pydantic.Field(
            alias="expiresAt", description="The date and time when the short link will expire in ISO-8601 format."
        ),
    ] = None
    """
    The date and time when the short link will expire in ISO-8601 format.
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

    proxy: bool = pydantic.Field()
    """
    Whether the short link uses Custom Social Media Cards feature.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the short link generated via `api.dub.co/metatags`. Will be used for Custom Social Media Cards if `proxy` is true.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The description of the short link generated via `api.dub.co/metatags`. Will be used for Custom Social Media Cards if `proxy` is true.
    """

    image: typing.Optional[str] = pydantic.Field(default=None)
    """
    The image of the short link generated via `api.dub.co/metatags`. Will be used for Custom Social Media Cards if `proxy` is true.
    """

    video: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    """

    rewrite: bool = pydantic.Field()
    """
    Whether the short link uses link cloaking.
    """

    do_index: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="doIndex"),
        pydantic.Field(alias="doIndex", description="Whether to allow search engines to index the short link."),
    ]
    """
    Whether to allow search engines to index the short link.
    """

    ios: typing.Optional[str] = pydantic.Field(default=None)
    """
    The iOS destination URL for the short link for iOS device targeting.
    """

    android: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Android destination URL for the short link for Android device targeting.
    """

    geo: typing.Optional[LinkSchemaGeo] = pydantic.Field(default=None)
    """
    Geo targeting information for the short link in JSON format `{[COUNTRY]: https://example.com }`. Learn more: https://d.to/geo
    """

    public_stats: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="publicStats"),
        pydantic.Field(alias="publicStats", description="Whether the short link's stats are publicly accessible."),
    ]
    """
    Whether the short link's stats are publicly accessible.
    """

    tag_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tagId"),
        pydantic.Field(
            alias="tagId",
            description="The unique ID of the tag assigned to the short link. This field is deprecated – use `tags` instead.",
        ),
    ] = None
    """
    The unique ID of the tag assigned to the short link. This field is deprecated – use `tags` instead.
    """

    tags: typing.Optional[typing.List[TagSchema]] = pydantic.Field(default=None)
    """
    The tags assigned to the short link.
    """

    webhook_ids: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="webhookIds"),
        pydantic.Field(
            alias="webhookIds", description="The IDs of the webhooks that the short link is associated with."
        ),
    ]
    """
    The IDs of the webhooks that the short link is associated with.
    """

    comments: typing.Optional[str] = pydantic.Field(default=None)
    """
    The comments for the short link.
    """

    short_link: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="shortLink"),
        pydantic.Field(
            alias="shortLink",
            description="The full URL of the short link, including the https protocol (e.g. `https://dub.sh/try`).",
        ),
    ]
    """
    The full URL of the short link, including the https protocol (e.g. `https://dub.sh/try`).
    """

    qr_code: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="qrCode"),
        pydantic.Field(
            alias="qrCode",
            description="The full URL of the QR code for the short link (e.g. `https://api.dub.co/qr?url=https://dub.sh/try`).",
        ),
    ]
    """
    The full URL of the QR code for the short link (e.g. `https://api.dub.co/qr?url=https://dub.sh/try`).
    """

    utm_source: typing.Optional[str] = pydantic.Field(default=None)
    """
    The UTM source of the short link.
    """

    utm_medium: typing.Optional[str] = pydantic.Field(default=None)
    """
    The UTM medium of the short link.
    """

    utm_campaign: typing.Optional[str] = pydantic.Field(default=None)
    """
    The UTM campaign of the short link.
    """

    utm_term: typing.Optional[str] = pydantic.Field(default=None)
    """
    The UTM term of the short link.
    """

    utm_content: typing.Optional[str] = pydantic.Field(default=None)
    """
    The UTM content of the short link.
    """

    user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userId"),
        pydantic.Field(alias="userId", description="The user ID of the creator of the short link."),
    ] = None
    """
    The user ID of the creator of the short link.
    """

    workspace_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="workspaceId"),
        pydantic.Field(alias="workspaceId", description="The workspace ID of the short link."),
    ]
    """
    The workspace ID of the short link.
    """

    clicks: float = pydantic.Field()
    """
    The number of clicks on the short link.
    """

    last_clicked: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastClicked"),
        pydantic.Field(alias="lastClicked", description="The date and time when the short link was last clicked."),
    ] = None
    """
    The date and time when the short link was last clicked.
    """

    leads: float = pydantic.Field()
    """
    [BETA]: The number of leads the short links has generated.
    """

    sales: float = pydantic.Field()
    """
    [BETA]: The number of sales the short links has generated.
    """

    sale_amount: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="saleAmount"),
        pydantic.Field(
            alias="saleAmount",
            description="[BETA]: The total dollar amount of sales the short links has generated (in cents).",
        ),
    ]
    """
    [BETA]: The total dollar amount of sales the short links has generated (in cents).
    """

    created_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The date and time when the short link was created."),
    ]
    """
    The date and time when the short link was created.
    """

    updated_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="The date and time when the short link was last updated."),
    ]
    """
    The date and time when the short link was last updated.
    """

    project_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="projectId"),
        pydantic.Field(
            alias="projectId",
            description="The project ID of the short link. This field is deprecated – use `workspaceId` instead.",
        ),
    ]
    """
    The project ID of the short link. This field is deprecated – use `workspaceId` instead.
    """

    program_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="programId"),
        pydantic.Field(alias="programId", description="The ID of the program the short link is associated with."),
    ] = None
    """
    The ID of the program the short link is associated with.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
