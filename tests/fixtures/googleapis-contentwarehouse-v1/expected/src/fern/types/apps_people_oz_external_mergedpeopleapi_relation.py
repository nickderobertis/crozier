

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_relation_relation_details import (
    AppsPeopleOzExternalMergedpeopleapiRelationRelationDetails,
)


class AppsPeopleOzExternalMergedpeopleapiRelation(UniversalBaseModel):
    """
    Relation stores the related person between the contact or profile and a third person. See go/relation-vs-relationship for relation vs relationship explanation. This field currently includes RelationshipToMe data in fields value and canonical_value for ContainerType CONTACT_ANNOTATION. This will be moved to RelationshipToMe in b/221081499.
    """

    canonical_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalValue"),
        pydantic.Field(
            alias="canonicalValue",
            description="Canonicalized `value` of the relation from this person to the user. This is currently used for data from contact annotations. Possible canonical values are based from http://google3/googledata/quality/aliases/relationship_en.config.",
        ),
    ] = None
    """
    Canonicalized `value` of the relation from this person to the user. This is currently used for data from contact annotations. Possible canonical values are based from http://google3/googledata/quality/aliases/relationship_en.config.
    """

    formatted_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formattedType"),
        pydantic.Field(
            alias="formattedType",
            description="The `type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.",
        ),
    ] = None
    """
    The `type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    relation_details: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiRelationRelationDetails],
        FieldMetadata(alias="relationDetails"),
        pydantic.Field(
            alias="relationDetails",
            description="The person whose email matches the Relation.value field, if it is a valid email address. This field is read-only and ignored on update.",
        ),
    ] = None
    """
    The person whose email matches the Relation.value field, if it is a valid email address. This field is read-only and ignored on update.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The relation type. The type can be free form or one of these predefined values: * `spouse` * `child` * `mother` * `father` * `parent` * `brother` * `sister` * `friend` * `relative` * `domesticPartner` * `manager` * `assistant` * `referredBy` * `partner`
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The person this relation applies to. Custom value provided by the user.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
