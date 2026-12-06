

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_moderation_response_results_item_category_applied_input_types_harassment_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesHarassmentItem,
)
from .create_moderation_response_results_item_category_applied_input_types_harassment_threatening_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesHarassmentThreateningItem,
)
from .create_moderation_response_results_item_category_applied_input_types_hate_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesHateItem,
)
from .create_moderation_response_results_item_category_applied_input_types_hate_threatening_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesHateThreateningItem,
)
from .create_moderation_response_results_item_category_applied_input_types_illicit_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesIllicitItem,
)
from .create_moderation_response_results_item_category_applied_input_types_illicit_violent_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesIllicitViolentItem,
)
from .create_moderation_response_results_item_category_applied_input_types_self_harm_instructions_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmInstructionsItem,
)
from .create_moderation_response_results_item_category_applied_input_types_self_harm_intent_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmIntentItem,
)
from .create_moderation_response_results_item_category_applied_input_types_self_harm_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmItem,
)
from .create_moderation_response_results_item_category_applied_input_types_sexual_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualItem,
)
from .create_moderation_response_results_item_category_applied_input_types_sexual_minors_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualMinorsItem,
)
from .create_moderation_response_results_item_category_applied_input_types_violence_graphic_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceGraphicItem,
)
from .create_moderation_response_results_item_category_applied_input_types_violence_item import (
    CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceItem,
)


class CreateModerationResponseResultsItemCategoryAppliedInputTypes(UniversalBaseModel):
    """
    A list of the categories along with the input type(s) that the score applies to.
    """

    hate: typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesHateItem] = pydantic.Field()
    """
    The applied input type(s) for the category 'hate'.
    """

    hate_threatening: typing_extensions.Annotated[
        typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesHateThreateningItem],
        FieldMetadata(alias="hate/threatening"),
        pydantic.Field(
            alias="hate/threatening", description="The applied input type(s) for the category 'hate/threatening'."
        ),
    ]
    """
    The applied input type(s) for the category 'hate/threatening'.
    """

    harassment: typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesHarassmentItem] = (
        pydantic.Field()
    )
    """
    The applied input type(s) for the category 'harassment'.
    """

    harassment_threatening: typing_extensions.Annotated[
        typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesHarassmentThreateningItem],
        FieldMetadata(alias="harassment/threatening"),
        pydantic.Field(
            alias="harassment/threatening",
            description="The applied input type(s) for the category 'harassment/threatening'.",
        ),
    ]
    """
    The applied input type(s) for the category 'harassment/threatening'.
    """

    illicit: typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesIllicitItem] = pydantic.Field()
    """
    The applied input type(s) for the category 'illicit'.
    """

    illicit_violent: typing_extensions.Annotated[
        typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesIllicitViolentItem],
        FieldMetadata(alias="illicit/violent"),
        pydantic.Field(
            alias="illicit/violent", description="The applied input type(s) for the category 'illicit/violent'."
        ),
    ]
    """
    The applied input type(s) for the category 'illicit/violent'.
    """

    self_harm: typing_extensions.Annotated[
        typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmItem],
        FieldMetadata(alias="self-harm"),
        pydantic.Field(alias="self-harm", description="The applied input type(s) for the category 'self-harm'."),
    ]
    """
    The applied input type(s) for the category 'self-harm'.
    """

    self_harm_intent: typing_extensions.Annotated[
        typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmIntentItem],
        FieldMetadata(alias="self-harm/intent"),
        pydantic.Field(
            alias="self-harm/intent", description="The applied input type(s) for the category 'self-harm/intent'."
        ),
    ]
    """
    The applied input type(s) for the category 'self-harm/intent'.
    """

    self_harm_instructions: typing_extensions.Annotated[
        typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesSelfHarmInstructionsItem],
        FieldMetadata(alias="self-harm/instructions"),
        pydantic.Field(
            alias="self-harm/instructions",
            description="The applied input type(s) for the category 'self-harm/instructions'.",
        ),
    ]
    """
    The applied input type(s) for the category 'self-harm/instructions'.
    """

    sexual: typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualItem] = pydantic.Field()
    """
    The applied input type(s) for the category 'sexual'.
    """

    sexual_minors: typing_extensions.Annotated[
        typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesSexualMinorsItem],
        FieldMetadata(alias="sexual/minors"),
        pydantic.Field(
            alias="sexual/minors", description="The applied input type(s) for the category 'sexual/minors'."
        ),
    ]
    """
    The applied input type(s) for the category 'sexual/minors'.
    """

    violence: typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceItem] = pydantic.Field()
    """
    The applied input type(s) for the category 'violence'.
    """

    violence_graphic: typing_extensions.Annotated[
        typing.List[CreateModerationResponseResultsItemCategoryAppliedInputTypesViolenceGraphicItem],
        FieldMetadata(alias="violence/graphic"),
        pydantic.Field(
            alias="violence/graphic", description="The applied input type(s) for the category 'violence/graphic'."
        ),
    ]
    """
    The applied input type(s) for the category 'violence/graphic'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
