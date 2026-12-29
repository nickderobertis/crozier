

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductAssetBackedProductsItemAssetType(enum.StrEnum):
    """
    Defines the specific category of collateral pledged to secure a financial product, applicable across both conventional and Islamic finance structures. This field classifies the nature of the asset or guarantee—such as real estate, salary assignment, or vehicle lien—used to mitigate credit risk and support underwriting decisions.
    """

    PROPERTY = "Property"
    SALARY_ASSIGNMENT = "SalaryAssignment"
    END_OF_SERVICE_GRATUITY = "EndOfServiceGratuity"
    SALARY_AND_GRATUITY_ASSIGNMENT = "SalaryAndGratuityAssignment"
    FIXED_DEPOSIT_LIEN = "FixedDepositLien"
    VEHICLE = "Vehicle"
    TAKAFUL_POLICY = "TakafulPolicy"
    RAHN = "Rahn"
    POST_DATED_CHEQUE = "PostDatedCheque"
    OTHER = "Other"

    def visit(
        self,
        property: typing.Callable[[], T_Result],
        salary_assignment: typing.Callable[[], T_Result],
        end_of_service_gratuity: typing.Callable[[], T_Result],
        salary_and_gratuity_assignment: typing.Callable[[], T_Result],
        fixed_deposit_lien: typing.Callable[[], T_Result],
        vehicle: typing.Callable[[], T_Result],
        takaful_policy: typing.Callable[[], T_Result],
        rahn: typing.Callable[[], T_Result],
        post_dated_cheque: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductAssetBackedProductsItemAssetType.PROPERTY:
            return property()
        if self is AeProductAssetBackedProductsItemAssetType.SALARY_ASSIGNMENT:
            return salary_assignment()
        if self is AeProductAssetBackedProductsItemAssetType.END_OF_SERVICE_GRATUITY:
            return end_of_service_gratuity()
        if self is AeProductAssetBackedProductsItemAssetType.SALARY_AND_GRATUITY_ASSIGNMENT:
            return salary_and_gratuity_assignment()
        if self is AeProductAssetBackedProductsItemAssetType.FIXED_DEPOSIT_LIEN:
            return fixed_deposit_lien()
        if self is AeProductAssetBackedProductsItemAssetType.VEHICLE:
            return vehicle()
        if self is AeProductAssetBackedProductsItemAssetType.TAKAFUL_POLICY:
            return takaful_policy()
        if self is AeProductAssetBackedProductsItemAssetType.RAHN:
            return rahn()
        if self is AeProductAssetBackedProductsItemAssetType.POST_DATED_CHEQUE:
            return post_dated_cheque()
        if self is AeProductAssetBackedProductsItemAssetType.OTHER:
            return other()
