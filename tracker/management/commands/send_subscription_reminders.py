# Import defaultdict to group subscriptions by user
from collections import defaultdict

# Import Django function to send emails
from django.core.mail import send_mail

# Import BaseCommand to create a custom Django management command
from django.core.management.base import BaseCommand

# Import F and Q objects for advanced database queries
from django.db.models import F, Q

# Import timezone utilities to get the current local date
from django.utils import timezone

# Import Subscription and UserProfile models
from tracker.models import Subscription, UserProfile


# Create a custom management command
class Command(BaseCommand):

    # Description shown when running "python manage.py help"
    help = 'Send email reminders for active subscriptions that are close to renewal.'

    # Add optional command-line arguments
    def add_arguments(self, parser):
        parser.add_argument(
            '--dry-run',                 # Optional flag
            action='store_true',         # If used, its value becomes True
            help='Show which reminders would be sent without sending emails.',
        )

    # Main function that runs when the command is executed
    def handle(self, *args, **options):

        # Get today's local date
        today = timezone.localdate()

        # Check whether --dry-run option was used
        dry_run = options['dry_run']

        # Dictionary to group subscriptions by user
        subscriptions_by_user = defaultdict(list)

        # Get all active subscriptions
        # whose renewal date is today or in the future
        # and whose reminder has not already been sent
        candidates = (
            Subscription.objects
            .select_related('user')   # Fetch related user in the same query (optimization)
            .filter(status='active', renewal_date__gte=today)
            .filter(
                Q(reminder_sent_for_renewal__isnull=True) |
                ~Q(reminder_sent_for_renewal=F('renewal_date'))
            )
            .order_by('user_id', 'renewal_date')
        )

        # Loop through every eligible subscription
        for subscription in candidates:

            # Get user's profile, or create one if it doesn't exist
            profile, _ = UserProfile.objects.get_or_create(user=subscription.user)

            # Skip if email reminders are disabled
            # or if the user has no email address
            if not profile.email_reminders or not subscription.user.email:
                continue

            # Calculate remaining days until renewal
            days_until_renewal = (subscription.renewal_date - today).days

            # Check whether reminder should be sent
            if days_until_renewal <= profile.reminder_days:

                # Group subscriptions under the same user
                subscriptions_by_user[subscription.user].append(subscription)

        # Counter to keep track of reminders sent
        sent_count = 0

        # Loop through each user and their subscriptions
        for user, subscriptions in subscriptions_by_user.items():

            # Email subject
            subject = 'Your subscription is coming to an end'

            # Initial lines of the email body
            lines = [
                f"Hi {user.first_name or user.username},",
                '',
                'Your subscription is coming to an end soon:',
                '',
            ]

            # Add every subscription to the email
            for subscription in subscriptions:

                # Calculate days remaining
                days = (subscription.renewal_date - today).days

                # Format renewal time
                when = 'today' if days == 0 else f'in {days} day{"s" if days != 1 else ""}'

                # Add subscription details
                lines.append(
                    f"- {subscription.name} ({subscription.provider}) renews {when} "
                    f"on {subscription.renewal_date:%b %d, %Y}. Cost: Rs. {subscription.cost}."
                )

            # Add closing message
            lines.extend([
                '',
                'Please review or cancel it before the renewal date if you do not want to continue.',
                '',
                'Subscription Tracker',
            ])

            # Join all lines into a single email message
            message = '\n'.join(lines)

            # If dry-run is enabled, only display what would happen
            if dry_run:
                self.stdout.write(
                    f"Would send reminder to {user.email} for {len(subscriptions)} subscription(s)."
                )

            # Otherwise, send the email
            else:
                send_mail(subject, message, None, [user.email], fail_silently=False)

                # Mark reminder as sent for each subscription
                for subscription in subscriptions:
                    subscription.reminder_sent_for_renewal = subscription.renewal_date

                    # Save only the updated field
                    subscription.save(update_fields=['reminder_sent_for_renewal'])

                # Increase reminder count
                sent_count += len(subscriptions)

        # Final output message
        if dry_run:
            self.stdout.write(self.style.SUCCESS('Dry run complete.'))
        else:
            self.stdout.write(
                self.style.SUCCESS(f'Sent {sent_count} subscription reminder(s).')
            )