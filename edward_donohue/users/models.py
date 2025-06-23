from datetime import datetime
from django.contrib.auth.models import AbstractUser
from django.db.models import (
    CharField,
    TextField,
    EmailField,
    OneToOneField,
    DateTimeField,
    DateField,
    IntegerField,
    DecimalField,
    BooleanField,
    ForeignKey,
    ManyToManyField,
    CASCADE
)
from django.urls import reverse
from django.utils.translation import gettext_lazy as _

from edward_donohue.users.managers import UserManager

from model_utils.models import TimeStampedModel


class User(AbstractUser):
    """
    Default custom user model for edward-donohue.
    If adding fields that need to be filled at user signup,
    check forms.SignupForm and forms.SocialSignupForms accordingly.
    """

    # First and last name do not cover name patterns around the globe
    name = CharField(_("Name of User"), blank=True, max_length=255)
    first_name = None  # type: ignore
    last_name = None  # type: ignore
    email = EmailField(_("email address"), unique=True)
    username = None  # type: ignore
    last_update = DateTimeField(_("last run automated update"), auto_now=False, auto_now_add=False, blank=True, null=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ['name']

    objects = UserManager()

    def username(self):
        return self.email.split('@')[0]

    def get_absolute_url(self) -> str:
        """Get URL for user's detail view.

        Returns:
            str: URL for user detail.

        """
        return reverse("users:detail", kwargs={"pk": self.id})


class UserWallet(TimeStampedModel):
    user = OneToOneField("users.User", verbose_name=_("User"), on_delete=CASCADE, related_name='userwallet')
    balance = DecimalField(verbose_name='Trade Balance', max_digits=20, decimal_places=2, default=0.00)
    gain = DecimalField(verbose_name='Trade Profit', max_digits=20, decimal_places=2, default=0.00)
    loss = DecimalField(verbose_name='Trade Loss', max_digits=20, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.user.email} | {self.balance}"

    def addBalance(self, amount, balance):
        if amount > 0:
            self.balance = amount + balance
            self.save()

    def subtractBalance(self, amount, balance):
        if amount > 0 and balance > 0:
            self.balance = balance - amount
            self.save()

class UserPoolWallet(TimeStampedModel):
    user = OneToOneField("users.User", verbose_name=_("User"), on_delete=CASCADE, related_name='userpoolwallet')
    balance = DecimalField(verbose_name='Trade Balance', max_digits=20, decimal_places=2, default=0.00)
    gain = DecimalField(verbose_name='Trade Profit', max_digits=20, decimal_places=2, default=0.00)
    loss = DecimalField(verbose_name='Trade Loss', max_digits=20, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.user.email} | {self.balance}"

class UserTradeHistory(TimeStampedModel):
    BUY = "BUY"
    SELL = "SELL"
    POOL = "POOL"
    TRADETYPE = (
        (BUY, BUY),
        (SELL, SELL),
        (POOL, POOL),
    )

    user = ForeignKey('users.User', related_name='trade_record', on_delete=CASCADE)
    amount = DecimalField(verbose_name='Amount', max_digits=20, decimal_places=2, default=0.00)
    profits = DecimalField(verbose_name='Profits', max_digits=20, decimal_places=2, default=0.00)
    losses = DecimalField(verbose_name='Losses', max_digits=20, decimal_places=2, default=0.00)
    pips = CharField(verbose_name="Pips Gained or Lossed", max_length=18, default="150")
    trade_type = CharField(verbose_name="Trade Order", max_length=5, choices=TRADETYPE, default=BUY)
    currency_pair = CharField(verbose_name="Pairs", max_length=18, default="USD/JPY", null=True, blank=True)

    def __str__(self):
        return f"{self.user.email} | {self.currency_pair} | $: {self.amount:2f} | PIPs: {self.pips}"

class TradingPool(TimeStampedModel):
    subscriber = ManyToManyField(User, verbose_name=_("Pool SUbscriber"), related_name='traders', blank=True)
    name = CharField(verbose_name=_("Pool Name or Currency Pair"), max_length=500)
    image_link = CharField(verbose_name="Pool Currency Image", max_length=500)
    description = TextField(_("Pool Description"))
    duration = IntegerField(_("Trading Duration (Months)"), default=3)
    min_amount = DecimalField(verbose_name=_("Minimum Traded Amount"), default=0.00, decimal_places=2, max_digits=20)
    max_amount = DecimalField(verbose_name=_("Maximum Traded Amount"), default=0.00, decimal_places=2, max_digits=20)
    profit = DecimalField(verbose_name=_("ROI"), default=0.00, decimal_places=2, max_digits=20)

    def __str__(self):
        return f"{self.name.title()} Trading Pool"

class TradedDetails(TimeStampedModel):
    user = ForeignKey(User, related_name="traded_pool", on_delete=CASCADE)
    pool = ForeignKey(TradingPool, related_name="traded_pool", on_delete=CASCADE)
    amount = DecimalField(verbose_name=_("Traded Amount"), default=0.00, decimal_places=2, max_digits=20)
    ending = DateField(auto_now=False, auto_now_add=False)
    confirmed = BooleanField(default=False)

    def __str__(self):
        return f"{self.pool.name} | {self.user.email} - ${self.amount} - {self.pool.duration} Months"
