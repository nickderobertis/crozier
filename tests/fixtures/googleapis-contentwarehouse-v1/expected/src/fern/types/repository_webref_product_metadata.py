

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_shopping_ids import KnowledgeAnswersIntentQueryShoppingIds


class RepositoryWebrefProductMetadata(UniversalBaseModel):
    """
    Products-specific information about the entity. Only available in QrefMetadata output. Next available tag: 16.
    """

    product_line_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="productLineId"),
        pydantic.Field(
            alias="productLineId",
            description="Shopping product line ids (typically moka product line tag) of this entity. Represents shopping product lines, such as iPhone or Canon EOS. Typically, we expect only one id. But keeping repeated, in case we want to merge or aggregate product lines. Using int64, as tag_id in commerce/datastore/processors/moka/proto/moka_annotations.proto.",
        ),
    ] = None
    """
    Shopping product line ids (typically moka product line tag) of this entity. Represents shopping product lines, such as iPhone or Canon EOS. Typically, we expect only one id. But keeping repeated, in case we want to merge or aggregate product lines. Using int64, as tag_id in commerce/datastore/processors/moka/proto/moka_annotations.proto.
    """

    shopping_ids: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryShoppingIds],
        FieldMetadata(alias="shoppingIds"),
        pydantic.Field(
            alias="shoppingIds",
            description="All ShoppingIds for this MID that need to be copied to IntentQuery (FunctionCall) if this MID is used in intent generation. See go/iql-shopping-ids for details.",
        ),
    ] = None
    """
    All ShoppingIds for this MID that need to be copied to IntentQuery (FunctionCall) if this MID is used in intent generation. See go/iql-shopping-ids for details.
    """

    variant_cluster_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="variantClusterId"),
        pydantic.Field(
            alias="variantClusterId", description="All unique variant cluster ids (shopping's GPCs) of this entity."
        ),
    ] = None
    """
    All unique variant cluster ids (shopping's GPCs) of this entity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
