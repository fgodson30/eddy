from django.core.management.base import BaseCommand
from datetime import datetime
from edward_donohue.users.models import UserPoolWallet, TradingPool, TradedDetails  # Replace with your actual user profile model
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = 'Updates user account information if the date is different from the current date.'

    def handle(self, *args, **kwargs):
        current_date = datetime.now().date()
        users_to_update = User.objects.filter(last_update__lt=current_date)

        for user in users_to_update:
            # Update user account information here
            # For example, if you have a function to update the user profile, call it here
            # For example, if your update function is called 'update_user_profile':
            # update_user_profile(user)
            user.last_update = current_date
            user.save()
            for p in user.traded_pool:
                if not p.ending < current_date :
                    user.userpoolwallet.balance +=  p.amount * p.pool.profit



        self.stdout.write(self.style.SUCCESS('User accounts updated successfully.'))
