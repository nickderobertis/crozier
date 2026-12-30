

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_shopping_shopping_attachment_offer_condition import QualityShoppingShoppingAttachmentOfferCondition
from .quality_shopping_shopping_attachment_offer_control_type import QualityShoppingShoppingAttachmentOfferControlType
from .quality_shopping_shopping_attachment_offer_non_displayable_brand_merchant_relationship import (
    QualityShoppingShoppingAttachmentOfferNonDisplayableBrandMerchantRelationship,
)
from .quality_shopping_shopping_attachment_offer_ref_type import QualityShoppingShoppingAttachmentOfferRefType
from .shopping_webentity_shopping_annotation_inferred_image import ShoppingWebentityShoppingAnnotationInferredImage
from .shopping_webentity_shopping_annotation_offer_availability_info import (
    ShoppingWebentityShoppingAnnotationOfferAvailabilityInfo,
)
from .shopping_webentity_shopping_annotation_sori_version_id import ShoppingWebentityShoppingAnnotationSoriVersionId


class QualityShoppingShoppingAttachmentOffer(UniversalBaseModel):
    condition: typing.Optional[QualityShoppingShoppingAttachmentOfferCondition] = None
    control_type: typing_extensions.Annotated[
        typing.Optional[QualityShoppingShoppingAttachmentOfferControlType],
        FieldMetadata(alias="controlType"),
        pydantic.Field(alias="controlType"),
    ] = None
    fingerprint_of_offer_urls: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="fingerprintOfOfferUrls"),
        pydantic.Field(
            alias="fingerprintOfOfferUrls",
            description="fingerprint of original offer item_urland mobile_offer_url (if present) to be able to understand if offer data came from different url.",
        ),
    ] = None
    """
    fingerprint of original offer item_urland mobile_offer_url (if present) to be able to understand if offer data came from different url.
    """

    gtin_value: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="gtinValue"),
        pydantic.Field(alias="gtinValue", description="Global trade item number (GTIN)."),
    ] = None
    """
    Global trade item number (GTIN).
    """

    image_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="imageId"),
        pydantic.Field(
            alias="imageId", description="image_id is sorted and distinct for efficient search during serving."
        ),
    ] = None
    """
    image_id is sorted and distinct for efficient search during serving.
    """

    inferred_images: typing_extensions.Annotated[
        typing.Optional[typing.List[ShoppingWebentityShoppingAnnotationInferredImage]],
        FieldMetadata(alias="inferredImages"),
        pydantic.Field(
            alias="inferredImages",
            description="inferred_images are sorted by inferred_image_id for efficient search during serving.",
        ),
    ] = None
    """
    inferred_images are sorted by inferred_image_id for efficient search during serving.
    """

    is_lens_buildable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLensBuildable"),
        pydantic.Field(
            alias="isLensBuildable",
            description="Is the offer Lens buildable. The corresponding field in Shopping Annotation is SurfaceSelection.",
        ),
    ] = None
    """
    Is the offer Lens buildable. The corresponding field in Shopping Annotation is SurfaceSelection.
    """

    matching_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="matchingType"),
        pydantic.Field(
            alias="matchingType",
            description="information about methods used to match offer with indexed url. See shopping_annotation.proto",
        ),
    ] = None
    """
    information about methods used to match offer with indexed url. See shopping_annotation.proto
    """

    merchant_account_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="merchantAccountId"),
        pydantic.Field(alias="merchantAccountId", description="account_id of the merchant in shopping systems."),
    ] = None
    """
    account_id of the merchant in shopping systems.
    """

    merchant_item_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="merchantItemId"),
        pydantic.Field(
            alias="merchantItemId", description="merchant_item_id is meaningless without the merchant_account_id."
        ),
    ] = None
    """
    merchant_item_id is meaningless without the merchant_account_id.
    """

    non_displayable_brand_merchant_relationship: typing_extensions.Annotated[
        typing.Optional[QualityShoppingShoppingAttachmentOfferNonDisplayableBrandMerchantRelationship],
        FieldMetadata(alias="nonDisplayableBrandMerchantRelationship"),
        pydantic.Field(
            alias="nonDisplayableBrandMerchantRelationship",
            description="direct to consumer brand merchant relationship",
        ),
    ] = None
    """
    direct to consumer brand merchant relationship
    """

    non_displayable_currency: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nonDisplayableCurrency"),
        pydantic.Field(alias="nonDisplayableCurrency"),
    ] = None
    non_displayable_organic_score_millis: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nonDisplayableOrganicScoreMillis"),
        pydantic.Field(
            alias="nonDisplayableOrganicScoreMillis",
            description="Normalized riskiness score for Organic destinations. It's in range [1,1000] with 1 being the worst score and 1000 being the best.",
        ),
    ] = None
    """
    Normalized riskiness score for Organic destinations. It's in range [1,1000] with 1 being the worst score and 1000 being the best.
    """

    non_displayable_stale_availability: typing_extensions.Annotated[
        typing.Optional[ShoppingWebentityShoppingAnnotationOfferAvailabilityInfo],
        FieldMetadata(alias="nonDisplayableStaleAvailability"),
        pydantic.Field(
            alias="nonDisplayableStaleAvailability",
            description="This is experimental, not filled in yet and not intended to be used. Please contact buyable-corpus@ before considering using this field.",
        ),
    ] = None
    """
    This is experimental, not filled in yet and not intended to be used. Please contact buyable-corpus@ before considering using this field.
    """

    offer_docid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="offerDocid"), pydantic.Field(alias="offerDocid")
    ] = None
    ref_type: typing_extensions.Annotated[
        typing.Optional[QualityShoppingShoppingAttachmentOfferRefType],
        FieldMetadata(alias="refType"),
        pydantic.Field(alias="refType"),
    ] = None
    sori_version_id: typing_extensions.Annotated[
        typing.Optional[ShoppingWebentityShoppingAnnotationSoriVersionId],
        FieldMetadata(alias="soriVersionId"),
        pydantic.Field(alias="soriVersionId"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
