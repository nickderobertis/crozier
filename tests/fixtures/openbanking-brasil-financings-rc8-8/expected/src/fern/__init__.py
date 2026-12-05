



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        EnumProductSubType,
        EnumProductType,
        FinancingsBalloonPayment,
        FinancingsChargeOverParcel,
        FinancingsChargeOverParcelChargeType,
        FinancingsContract,
        FinancingsContractAmortizationScheduled,
        FinancingsContractFee,
        FinancingsContractFeeFeeCharge,
        FinancingsContractFeeFeeChargeType,
        FinancingsContractInstalmentPeriodicity,
        FinancingsContractInterestRate,
        FinancingsContractInterestRateCalculation,
        FinancingsContractInterestRateInterestRateType,
        FinancingsContractInterestRateReferentialRateIndexerSubType,
        FinancingsContractInterestRateReferentialRateIndexerType,
        FinancingsContractInterestRateTaxPeriodicity,
        FinancingsContractInterestRateTaxType,
        FinancingsFeeOverParcel,
        FinancingsFinanceCharge,
        FinancingsFinanceChargeChargeType,
        FinancingsInstalments,
        FinancingsInstalmentsTypeContractRemaining,
        FinancingsInstalmentsTypeNumberOfInstalments,
        FinancingsListContract,
        FinancingsOverParcel,
        FinancingsPayments,
        FinancingsReleases,
        FinancingsWarranties,
        FinancingsWarrantiesWarrantySubType,
        FinancingsWarrantiesWarrantyType,
        Links,
        Meta,
        OauthScope,
        ResponseError,
        ResponseErrorErrorsItem,
        ResponseFinancingsContract,
        ResponseFinancingsContractList,
        ResponseFinancingsInstalments,
        ResponseFinancingsPayments,
        ResponseFinancingsWarranties,
    )
    from .errors import (
        BadRequestError,
        ForbiddenError,
        InternalServerError,
        MethodNotAllowedError,
        NotAcceptableError,
        NotFoundError,
        TooManyRequestsError,
        UnauthorizedError,
    )
    from . import financings
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EnumProductSubType": ".types",
    "EnumProductType": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "FinancingsBalloonPayment": ".types",
    "FinancingsChargeOverParcel": ".types",
    "FinancingsChargeOverParcelChargeType": ".types",
    "FinancingsContract": ".types",
    "FinancingsContractAmortizationScheduled": ".types",
    "FinancingsContractFee": ".types",
    "FinancingsContractFeeFeeCharge": ".types",
    "FinancingsContractFeeFeeChargeType": ".types",
    "FinancingsContractInstalmentPeriodicity": ".types",
    "FinancingsContractInterestRate": ".types",
    "FinancingsContractInterestRateCalculation": ".types",
    "FinancingsContractInterestRateInterestRateType": ".types",
    "FinancingsContractInterestRateReferentialRateIndexerSubType": ".types",
    "FinancingsContractInterestRateReferentialRateIndexerType": ".types",
    "FinancingsContractInterestRateTaxPeriodicity": ".types",
    "FinancingsContractInterestRateTaxType": ".types",
    "FinancingsFeeOverParcel": ".types",
    "FinancingsFinanceCharge": ".types",
    "FinancingsFinanceChargeChargeType": ".types",
    "FinancingsInstalments": ".types",
    "FinancingsInstalmentsTypeContractRemaining": ".types",
    "FinancingsInstalmentsTypeNumberOfInstalments": ".types",
    "FinancingsListContract": ".types",
    "FinancingsOverParcel": ".types",
    "FinancingsPayments": ".types",
    "FinancingsReleases": ".types",
    "FinancingsWarranties": ".types",
    "FinancingsWarrantiesWarrantySubType": ".types",
    "FinancingsWarrantiesWarrantyType": ".types",
    "ForbiddenError": ".errors",
    "InternalServerError": ".errors",
    "Links": ".types",
    "Meta": ".types",
    "MethodNotAllowedError": ".errors",
    "NotAcceptableError": ".errors",
    "NotFoundError": ".errors",
    "OauthScope": ".types",
    "ResponseError": ".types",
    "ResponseErrorErrorsItem": ".types",
    "ResponseFinancingsContract": ".types",
    "ResponseFinancingsContractList": ".types",
    "ResponseFinancingsInstalments": ".types",
    "ResponseFinancingsPayments": ".types",
    "ResponseFinancingsWarranties": ".types",
    "TooManyRequestsError": ".errors",
    "UnauthorizedError": ".errors",
    "__version__": ".version",
    "financings": ".financings",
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
    "AsyncFernApi",
    "BadRequestError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EnumProductSubType",
    "EnumProductType",
    "FernApi",
    "FernApiEnvironment",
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
    "ForbiddenError",
    "InternalServerError",
    "Links",
    "Meta",
    "MethodNotAllowedError",
    "NotAcceptableError",
    "NotFoundError",
    "OauthScope",
    "ResponseError",
    "ResponseErrorErrorsItem",
    "ResponseFinancingsContract",
    "ResponseFinancingsContractList",
    "ResponseFinancingsInstalments",
    "ResponseFinancingsPayments",
    "ResponseFinancingsWarranties",
    "TooManyRequestsError",
    "UnauthorizedError",
    "__version__",
    "financings",
]
