from datetime import datetime
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model

from .models import UserWallet, UserTradeHistory, TradingPool, UserPoolWallet, TradedDetails

User = get_user_model()

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        User.objects.filter(email=instance.email).update(last_update=datetime.now().date())
        UserWallet.objects.create(user=instance, balance=0.00)
        UserPoolWallet.objects.create(user=instance, balance=0.00)

@receiver(post_save, sender=UserTradeHistory)
def update_user_wallet(sender, instance, created, **kwargs):
    if created and instance.trade_type != "POOL":
        walletbal = UserWallet.objects.get(user=instance.user).balance
        UserWallet.objects.filter(user=instance.user).update(balance=walletbal + instance.amount, gain=instance.profits, loss=instance.losses)

@receiver(post_save, sender=TradedDetails)
def update_user_pool_wallet_and_transaction_history(sender, instance, created, *args, **kwargs):
    if not instance.confirmed and instance.amount >= instance.pool.min_amount:
        walletbal = UserPoolWallet.objects.get(user=instance.user).balance
        UserPoolWallet.objects.filter(user=instance.user).update(balance=walletbal + instance.amount, gain=0, loss=0)
        UserTradeHistory.objects.create(
            user=instance.user,
            amount=instance.amount,
            profits=0,
            losses=0.00,
            pips=0.00,
            trade_type="POOL",
            currency_pair=instance.pool.name
        )
        instance.confirmed = True
        instance.save(update_fields=["confirmed"])
