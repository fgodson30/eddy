from decimal import Decimal
import random
from django.contrib.auth import get_user_model
from django.db.models import F
from datetime import datetime, timedelta
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.mail import send_mail
from django.contrib.messages.views import SuccessMessageMixin
from django.http import JsonResponse
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.views.generic import DetailView, RedirectView, UpdateView, FormView, TemplateView, ListView
from edward_donohue.users.forms import EditFullnameForm

from edward_donohue.users.models import TradedDetails, TradingPool, UserTradeHistory

User = get_user_model()


class UserDetailView(LoginRequiredMixin, DetailView):
    model = User
    slug_field = "id"
    slug_url_kwarg = "id"

    def get_queryset(self):
        current_date = datetime.now().date()
        user = self.request.user

        days_since_last_update = (current_date - user.last_update.date()).days

        print(user.last_update.date())
        print(current_date)

        if days_since_last_update > 0 and TradedDetails.objects.filter(user=user, ending__gte=current_date).exists():
            user.last_update = current_date
            user.save(update_fields=['last_update'])

            traded_details = TradedDetails.objects.filter(user=user, ending__gte=current_date)

            for p in traded_details:
                profit = p.pool.profit
                random_profit = profit

                user.userpoolwallet.balance += p.amount * (Decimal(random_profit) * days_since_last_update)
                user.userpoolwallet.gain = F('gain') + p.amount * Decimal(random_profit)

                # Save the updated balance and gain/loss
                user.userpoolwallet.save(update_fields=['balance', 'gain'])

                UserTradeHistory.objects.create(
                    user=user,
                    amount=p.amount * Decimal(random_profit),
                    profits=p.amount * Decimal(random_profit),
                    losses=0.00,
                    pips=0.00,
                    trade_type="POOL",
                    currency_pair=p.pool.name
                )
        return super().get_queryset()


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["trading_pool"] = TradingPool.objects.filter(subscriber = self.request.user)
        context['histories'] = UserTradeHistory.objects.filter(user=self.request.user).order_by("-modified")
        return context

user_detail_view = UserDetailView.as_view()

class MarketView(LoginRequiredMixin, TemplateView):
    template_name = 'users/market.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['object'] = self.request.user
        return context

market_view = MarketView.as_view()

class UserUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = User
    fields = ["name"]
    success_message = _("Information successfully updated")

    def get_success_url(self):
        assert self.request.user.is_authenticated  # for mypy to know that the user is authenticated
        return self.request.user.get_absolute_url()

    def get_object(self):
        return self.request.user

user_update_view = UserUpdateView.as_view()


class UserRedirectView(LoginRequiredMixin, RedirectView):
    permanent = False

    def get_redirect_url(self):
        return reverse("users:detail", kwargs={"pk": self.request.user.pk})

user_redirect_view = UserRedirectView.as_view()


class PoolList(LoginRequiredMixin, ListView):
    model = TradingPool
    template_name = "users/pools.html"
    context_object_name = "objects"

pool_list = PoolList.as_view()


def subscribe_to_pool(request, pk):
    if request.user.is_authenticated:
        trading = TradingPool.objects.get(pk=pk)
        # Get the current date
        current_date = datetime.now().date()

        # Add three months to the current date
        three_months_later = current_date + timedelta(days=3*30)  # Approximating 30 days per month
        TradedDetails.objects.create(user=request.user, pool=trading, amount=0.00, ending=three_months_later)
        trading.subscriber.add(request.user)
        # Send an email to the user with the updated balance
        subject = 'New Pool Subscription'
        message = f'{request.user.email} has subscribed to {trading.name}. \n Please ensure to send the wallet to pay the amount into via mail and update the amount paid in the traded model so the user\'s ROI can be calculated.'
        from_email = "info@tdprivateclientwealth.com"
        recipient_list = [request.user.email]  # Replace with the user's email address
        send_mail(subject, message, from_email, recipient_list, fail_silently=False)

        return redirect(f"/users/{request.user.id}/")
    else:
        return redirect(reverse('account_login'))


def unsubscribe_to_pool(request, pk):
    if request.user.is_authenticated:
        trading = TradingPool.objects.get(pk=pk)
        trading.subscriber.remove(request.user)
        TradedDetails.objects.get(user=request.user, pool=trading).delete()

        subject = 'Pool Unsubscription'
        message = f'{request.user.email} has unsubscribed from {trading.name}. \n Please ensure to send email asking if the would like to withdraw their current balance.'
        from_email = "info@tdprivateclientwealth.com"
        recipient_list = [request.user.email]  # Replace with the user's email address
        send_mail(subject, message, from_email, recipient_list, fail_silently=False)

        return redirect(f"/users/{request.user.id}/")
    else:
        return redirect(reverse('account_login'))



class EditFullnameView(LoginRequiredMixin, FormView):
    template_name = 'edit_fullname.html'
    form_class = EditFullnameForm

    def form_valid(self, form):
        fullname = form.cleaned_data['name']
        user_profile = self.request.user  # Assuming you have a UserProfile linked to the User model
        user_profile.name = fullname
        user_profile.save()
        return JsonResponse({'message': 'Fullname updated successfully.'}, status=200)

    def form_invalid(self, form):
        return JsonResponse({'errors': form.errors, "message":"Failed updating Fullname"}, status=400)

edit_fullname = EditFullnameView.as_view()
