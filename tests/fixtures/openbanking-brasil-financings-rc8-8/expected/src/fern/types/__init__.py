



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .enum_product_sub_type import EnumProductSubType
    from .enum_product_type import EnumProductType
    from .financings_balloon_payment import FinancingsBalloonPayment
    from .financings_charge_over_parcel import FinancingsChargeOverParcel
    from .financings_charge_over_parcel_charge_type import FinancingsChargeOverParcelChargeType
    from .financings_contract import FinancingsContract
    from .financings_contract_amortization_scheduled import FinancingsContractAmortizationScheduled
    from .financings_contract_fee import FinancingsContractFee
    from .financings_contract_fee_fee_charge import FinancingsContractFeeFeeCharge
    from .financings_contract_fee_fee_charge_type import FinancingsContractFeeFeeChargeType
    from .financings_contract_instalment_periodicity import FinancingsContractInstalmentPeriodicity
    from .financings_contract_interest_rate import FinancingsContractInterestRate
    from .financings_contract_interest_rate_calculation import FinancingsContractInterestRateCalculation
    from .financings_contract_interest_rate_interest_rate_type import FinancingsContractInterestRateInterestRateType
    from .financings_contract_interest_rate_referential_rate_indexer_sub_type import (
        FinancingsContractInterestRateReferentialRateIndexerSubType,
    )
    from .financings_contract_interest_rate_referential_rate_indexer_type import (
        FinancingsContractInterestRateReferentialRateIndexerType,
    )
    from .financings_contract_interest_rate_tax_periodicity import FinancingsContractInterestRateTaxPeriodicity
    from .financings_contract_interest_rate_tax_type import FinancingsContractInterestRateTaxType
    from .financings_fee_over_parcel import FinancingsFeeOverParcel
    from .financings_finance_charge import FinancingsFinanceCharge
    from .financings_finance_charge_charge_type import FinancingsFinanceChargeChargeType
    from .financings_instalments import FinancingsInstalments
    from .financings_instalments_type_contract_remaining import FinancingsInstalmentsTypeContractRemaining
    from .financings_instalments_type_number_of_instalments import FinancingsInstalmentsTypeNumberOfInstalments
    from .financings_list_contract import FinancingsListContract
    from .financings_over_parcel import FinancingsOverParcel
    from .financings_payments import FinancingsPayments
    from .financings_releases import FinancingsReleases
    from .financings_warranties import FinancingsWarranties
    from .financings_warranties_warranty_sub_type import FinancingsWarrantiesWarrantySubType
    from .financings_warranties_warranty_type import FinancingsWarrantiesWarrantyType
    from .links import Links
    from .meta import Meta
    from .oauth_scope import OauthScope
    from .response_error import ResponseError
    from .response_error_errors_item import ResponseErrorErrorsItem
    from .response_financings_contract import ResponseFinancingsContract
    from .response_financings_contract_list import ResponseFinancingsContractList
    from .response_financings_instalments import ResponseFinancingsInstalments
    from .response_financings_payments import ResponseFinancingsPayments
    from .response_financings_warranties import ResponseFinancingsWarranties
_dynamic_imports: typing.Dict[str, str] = {
    "EnumProductSubType": ".enum_product_sub_type",
    "EnumProductType": ".enum_product_type",
    "FinancingsBalloonPayment": ".financings_balloon_payment",
    "FinancingsChargeOverParcel": ".financings_charge_over_parcel",
    "FinancingsChargeOverParcelChargeType": ".financings_charge_over_parcel_charge_type",
    "FinancingsContract": ".financings_contract",
    "FinancingsContractAmortizationScheduled": ".financings_contract_amortization_scheduled",
    "FinancingsContractFee": ".financings_contract_fee",
    "FinancingsContractFeeFeeCharge": ".financings_contract_fee_fee_charge",
    "FinancingsContractFeeFeeChargeType": ".financings_contract_fee_fee_charge_type",
    "FinancingsContractInstalmentPeriodicity": ".financings_contract_instalment_periodicity",
    "FinancingsContractInterestRate": ".financings_contract_interest_rate",
    "FinancingsContractInterestRateCalculation": ".financings_contract_interest_rate_calculation",
    "FinancingsContractInterestRateInterestRateType": ".financings_contract_interest_rate_interest_rate_type",
    "FinancingsContractInterestRateReferentialRateIndexerSubType": ".financings_contract_interest_rate_referential_rate_indexer_sub_type",
    "FinancingsContractInterestRateReferentialRateIndexerType": ".financings_contract_interest_rate_referential_rate_indexer_type",
    "FinancingsContractInterestRateTaxPeriodicity": ".financings_contract_interest_rate_tax_periodicity",
    "FinancingsContractInterestRateTaxType": ".financings_contract_interest_rate_tax_type",
    "FinancingsFeeOverParcel": ".financings_fee_over_parcel",
    "FinancingsFinanceCharge": ".financings_finance_charge",
    "FinancingsFinanceChargeChargeType": ".financings_finance_charge_charge_type",
    "FinancingsInstalments": ".financings_instalments",
    "FinancingsInstalmentsTypeContractRemaining": ".financings_instalments_type_contract_remaining",
    "FinancingsInstalmentsTypeNumberOfInstalments": ".financings_instalments_type_number_of_instalments",
    "FinancingsListContract": ".financings_list_contract",
    "FinancingsOverParcel": ".financings_over_parcel",
    "FinancingsPayments": ".financings_payments",
    "FinancingsReleases": ".financings_releases",
    "FinancingsWarranties": ".financings_warranties",
    "FinancingsWarrantiesWarrantySubType": ".financings_warranties_warranty_sub_type",
    "FinancingsWarrantiesWarrantyType": ".financings_warranties_warranty_type",
    "Links": ".links",
    "Meta": ".meta",
    "OauthScope": ".oauth_scope",
    "ResponseError": ".response_error",
    "ResponseErrorErrorsItem": ".response_error_errors_item",
    "ResponseFinancingsContract": ".response_financings_contract",
    "ResponseFinancingsContractList": ".response_financings_contract_list",
    "ResponseFinancingsInstalments": ".response_financings_instalments",
    "ResponseFinancingsPayments": ".response_financings_payments",
    "ResponseFinancingsWarranties": ".response_financings_warranties",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "EnumProductSubType",
    "EnumProductType",
    "FinancingsBalloonPayment",
    "FinancingsChargeOverParcel",
    "FinancingsChargeOverParcelChargeType",
    "FinancingsContract",
    "FinancingsContractAmortizationScheduled",
    "FinancingsContractFee",
    "FinancingsContractFeeFeeCharge",
    "FinancingsContractFeeFeeChargeType",
    "FinancingsContractInstalmentPeriodicity",
    "FinancingsContractInterestRate",
    "FinancingsContractInterestRateCalculation",
    "FinancingsContractInterestRateInterestRateType",
    "FinancingsContractInterestRateReferentialRateIndexerSubType",
    "FinancingsContractInterestRateReferentialRateIndexerType",
    "FinancingsContractInterestRateTaxPeriodicity",
    "FinancingsContractInterestRateTaxType",
    "FinancingsFeeOverParcel",
    "FinancingsFinanceCharge",
    "FinancingsFinanceChargeChargeType",
    "FinancingsInstalments",
    "FinancingsInstalmentsTypeContractRemaining",
    "FinancingsInstalmentsTypeNumberOfInstalments",
    "FinancingsListContract",
    "FinancingsOverParcel",
    "FinancingsPayments",
    "FinancingsReleases",
    "FinancingsWarranties",
    "FinancingsWarrantiesWarrantySubType",
    "FinancingsWarrantiesWarrantyType",
    "Links",
    "Meta",
    "OauthScope",
    "ResponseError",
    "ResponseErrorErrorsItem",
    "ResponseFinancingsContract",
    "ResponseFinancingsContractList",
    "ResponseFinancingsInstalments",
    "ResponseFinancingsPayments",
    "ResponseFinancingsWarranties",
]
