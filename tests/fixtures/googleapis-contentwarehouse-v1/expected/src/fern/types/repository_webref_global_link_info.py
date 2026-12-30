

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_link_info import RepositoryWebrefLinkInfo


class RepositoryWebrefGlobalLinkInfo(UniversalBaseModel):
    """
    Groups together the LinkInfo for all locales.
    """

    debug_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="debugTitle"),
        pydantic.Field(
            alias="debugTitle",
            description="A short human-readable name/title of the entity, similar to what is displayed at the top of a Hume page. Do not use for any production purpose as it does not provide guarantees for stability or policy checks (access requirements).",
        ),
    ] = None
    """
    A short human-readable name/title of the entity, similar to what is displayed at the top of a Hume page. Do not use for any production purpose as it does not provide guarantees for stability or policy checks (access requirements).
    """

    is_boosted_primary_weight_link: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isBoostedPrimaryWeightLink"),
        pydantic.Field(
            alias="isBoostedPrimaryWeightLink",
            description="Whether this is a BoostedPrimaryWeight link. For these links in some cases a higher weight is used for primary scoring.",
        ),
    ] = None
    """
    Whether this is a BoostedPrimaryWeight link. For these links in some cases a higher weight is used for primary scoring.
    """

    target_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="targetMid"),
        pydantic.Field(alias="targetMid", description="The mid of the linked entity."),
    ] = None
    """
    The mid of the linked entity.
    """

    variant_info: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefLinkInfo]],
        FieldMetadata(alias="variantInfo"),
        pydantic.Field(alias="variantInfo", description="The information about this link for each locale."),
    ] = None
    """
    The information about this link for each locale.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
