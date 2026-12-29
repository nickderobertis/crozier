

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Product(enum.StrEnum):
    """
    The PayPal product for which the customer is onboarded.
    """

    ALIPAY = "ALIPAY"
    BANCONTACT = "BANCONTACT"
    BLIK = "BLIK"
    EPS = "EPS"
    PPCP = "PPCP"
    EXPRESS_CHECKOUT = "EXPRESS_CHECKOUT"
    PAYMENT_METHODS = "PAYMENT_METHODS"
    ADVANCED_VAULTING = "ADVANCED_VAULTING"
    IDEAL = "IDEAL"
    MB_WAY = "MB_WAY"
    MULTIBANCO = "MULTIBANCO"
    PAYPAL_COMMERCE_PLATFORM_BUSINESS = "PAYPAL_COMMERCE_PLATFORM_BUSINESS"
    PPPLUS = "PPPLUS"
    PRZELEWY24 = "PRZELEWY24"
    SATISPAY = "SATISPAY"
    TRUSTLY = "TRUSTLY"
    WECHAT_PAY = "WECHAT_PAY"
    WEBSITE_PAYMENT_PRO = "WEBSITE_PAYMENT_PRO"
    ZETTLE = "ZETTLE"
    HYPERWALLET_PAYOUTS = "HYPERWALLET_PAYOUTS"

    def visit(
        self,
        alipay: typing.Callable[[], T_Result],
        bancontact: typing.Callable[[], T_Result],
        blik: typing.Callable[[], T_Result],
        eps: typing.Callable[[], T_Result],
        ppcp: typing.Callable[[], T_Result],
        express_checkout: typing.Callable[[], T_Result],
        payment_methods: typing.Callable[[], T_Result],
        advanced_vaulting: typing.Callable[[], T_Result],
        ideal: typing.Callable[[], T_Result],
        mb_way: typing.Callable[[], T_Result],
        multibanco: typing.Callable[[], T_Result],
        paypal_commerce_platform_business: typing.Callable[[], T_Result],
        ppplus: typing.Callable[[], T_Result],
        przelewy24: typing.Callable[[], T_Result],
        satispay: typing.Callable[[], T_Result],
        trustly: typing.Callable[[], T_Result],
        wechat_pay: typing.Callable[[], T_Result],
        website_payment_pro: typing.Callable[[], T_Result],
        zettle: typing.Callable[[], T_Result],
        hyperwallet_payouts: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Product.ALIPAY:
            return alipay()
        if self is Product.BANCONTACT:
            return bancontact()
        if self is Product.BLIK:
            return blik()
        if self is Product.EPS:
            return eps()
        if self is Product.PPCP:
            return ppcp()
        if self is Product.EXPRESS_CHECKOUT:
            return express_checkout()
        if self is Product.PAYMENT_METHODS:
            return payment_methods()
        if self is Product.ADVANCED_VAULTING:
            return advanced_vaulting()
        if self is Product.IDEAL:
            return ideal()
        if self is Product.MB_WAY:
            return mb_way()
        if self is Product.MULTIBANCO:
            return multibanco()
        if self is Product.PAYPAL_COMMERCE_PLATFORM_BUSINESS:
            return paypal_commerce_platform_business()
        if self is Product.PPPLUS:
            return ppplus()
        if self is Product.PRZELEWY24:
            return przelewy24()
        if self is Product.SATISPAY:
            return satispay()
        if self is Product.TRUSTLY:
            return trustly()
        if self is Product.WECHAT_PAY:
            return wechat_pay()
        if self is Product.WEBSITE_PAYMENT_PRO:
            return website_payment_pro()
        if self is Product.ZETTLE:
            return zettle()
        if self is Product.HYPERWALLET_PAYOUTS:
            return hyperwallet_payouts()
