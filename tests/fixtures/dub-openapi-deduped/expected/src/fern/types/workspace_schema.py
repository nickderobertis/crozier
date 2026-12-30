

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workspace_schema_domains_item import WorkspaceSchemaDomainsItem
from .workspace_schema_plan import WorkspaceSchemaPlan
from .workspace_schema_users_item import WorkspaceSchemaUsersItem


class WorkspaceSchema(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The unique ID of the workspace.
    """

    name: str = pydantic.Field()
    """
    The name of the workspace.
    """

    slug: str = pydantic.Field()
    """
    The slug of the workspace.
    """

    logo: typing.Optional[str] = pydantic.Field(default=None)
    """
    The logo of the workspace.
    """

    invite_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inviteCode"),
        pydantic.Field(alias="inviteCode", description="The invite code of the workspace."),
    ] = None
    """
    The invite code of the workspace.
    """

    plan: WorkspaceSchemaPlan = pydantic.Field()
    """
    The plan of the workspace.
    """

    stripe_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stripeId"),
        pydantic.Field(alias="stripeId", description="The Stripe ID of the workspace."),
    ] = None
    """
    The Stripe ID of the workspace.
    """

    billing_cycle_start: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="billingCycleStart"),
        pydantic.Field(
            alias="billingCycleStart", description="The date and time when the billing cycle starts for the workspace."
        ),
    ]
    """
    The date and time when the billing cycle starts for the workspace.
    """

    payment_failed_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="paymentFailedAt"),
        pydantic.Field(
            alias="paymentFailedAt", description="The date and time when the payment failed for the workspace."
        ),
    ] = None
    """
    The date and time when the payment failed for the workspace.
    """

    stripe_connect_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stripeConnectId"),
        pydantic.Field(
            alias="stripeConnectId", description="[BETA – Dub Conversions]: The Stripe Connect ID of the workspace."
        ),
    ] = None
    """
    [BETA – Dub Conversions]: The Stripe Connect ID of the workspace.
    """

    payout_method_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="payoutMethodId"),
        pydantic.Field(
            alias="payoutMethodId",
            description="[BETA – Dub Partners]: The ID of the payment method for partner payouts.",
        ),
    ] = None
    """
    [BETA – Dub Partners]: The ID of the payment method for partner payouts.
    """

    usage: float = pydantic.Field()
    """
    The usage of the workspace.
    """

    usage_limit: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="usageLimit"),
        pydantic.Field(alias="usageLimit", description="The usage limit of the workspace."),
    ]
    """
    The usage limit of the workspace.
    """

    links_usage: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="linksUsage"),
        pydantic.Field(alias="linksUsage", description="The links usage of the workspace."),
    ]
    """
    The links usage of the workspace.
    """

    links_limit: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="linksLimit"),
        pydantic.Field(alias="linksLimit", description="The links limit of the workspace."),
    ]
    """
    The links limit of the workspace.
    """

    sales_usage: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="salesUsage"),
        pydantic.Field(
            alias="salesUsage",
            description="The dollar amount of tracked revenue in the current billing cycle (in cents).",
        ),
    ]
    """
    The dollar amount of tracked revenue in the current billing cycle (in cents).
    """

    sales_limit: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="salesLimit"),
        pydantic.Field(
            alias="salesLimit", description="The limit of tracked revenue in the current billing cycle (in cents)."
        ),
    ]
    """
    The limit of tracked revenue in the current billing cycle (in cents).
    """

    domains_limit: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="domainsLimit"),
        pydantic.Field(alias="domainsLimit", description="The domains limit of the workspace."),
    ]
    """
    The domains limit of the workspace.
    """

    tags_limit: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="tagsLimit"),
        pydantic.Field(alias="tagsLimit", description="The tags limit of the workspace."),
    ]
    """
    The tags limit of the workspace.
    """

    users_limit: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="usersLimit"),
        pydantic.Field(alias="usersLimit", description="The users limit of the workspace."),
    ]
    """
    The users limit of the workspace.
    """

    ai_usage: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="aiUsage"),
        pydantic.Field(alias="aiUsage", description="The AI usage of the workspace."),
    ]
    """
    The AI usage of the workspace.
    """

    ai_limit: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="aiLimit"),
        pydantic.Field(alias="aiLimit", description="The AI limit of the workspace."),
    ]
    """
    The AI limit of the workspace.
    """

    conversion_enabled: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="conversionEnabled"),
        pydantic.Field(
            alias="conversionEnabled",
            description="Whether the workspace has conversion tracking enabled (d.to/conversions).",
        ),
    ]
    """
    Whether the workspace has conversion tracking enabled (d.to/conversions).
    """

    dot_link_claimed: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="dotLinkClaimed"),
        pydantic.Field(
            alias="dotLinkClaimed", description="Whether the workspace has claimed a free .link domain. (dub.link/free)"
        ),
    ]
    """
    Whether the workspace has claimed a free .link domain. (dub.link/free)
    """

    partners_enabled: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="partnersEnabled"),
        pydantic.Field(alias="partnersEnabled", description="Whether the workspace has Dub Partners enabled."),
    ]
    """
    Whether the workspace has Dub Partners enabled.
    """

    created_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The date and time when the workspace was created."),
    ]
    """
    The date and time when the workspace was created.
    """

    users: typing.List[WorkspaceSchemaUsersItem] = pydantic.Field()
    """
    The role of the authenticated user in the workspace.
    """

    domains: typing.List[WorkspaceSchemaDomainsItem] = pydantic.Field()
    """
    The domains of the workspace.
    """

    flags: typing.Optional[typing.Dict[str, bool]] = pydantic.Field(default=None)
    """
    The feature flags of the workspace, indicating which features are enabled.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
