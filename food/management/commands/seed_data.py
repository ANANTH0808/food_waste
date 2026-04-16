"""
Management command to populate the database with realistic demo data.

Usage:
    python manage.py seed_data           # fresh seed (wipes existing data)
    python manage.py seed_data --keep    # skip if data already exists
"""

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta

from food.models import Food
from requests.models import FoodRequest

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed the database with realistic demo data for portfolio / testing'

    def add_arguments(self, parser):
        parser.add_argument(
            '--keep',
            action='store_true',
            help='Skip seeding if data already exists',
        )

    def handle(self, *args, **options):
        if options['keep'] and User.objects.filter(username='admin_demo').exists():
            self.stdout.write('Demo data already exists. Use without --keep to re-seed.')
            return

        self._clear_existing()
        users = self._create_users()
        foods = self._create_food_listings(users)
        self._create_requests(users, foods)

        self.stdout.write(self.style.SUCCESS('\nDemo data seeded successfully!'))
        self.stdout.write('\nLogin credentials:')
        self.stdout.write('  Admin  -> admin_demo   /  Admin@123  (Django admin)')
        self.stdout.write('  Donor  -> user_demo    /  User@123')
        self.stdout.write('  NGO    -> hope_ngo     /  Demo@1234')
        self.stdout.write('\nRun: python manage.py runserver')

    # ── Helpers ────────────────────────────────────────────────────────

    def _clear_existing(self):
        FoodRequest.objects.all().delete()
        Food.objects.all().delete()
        User.objects.all().delete()
        self.stdout.write('Cleared previous demo data.')

    def _create_users(self):
        # Django admin superuser
        admin = User.objects.create_superuser(
            username='admin_demo',
            email='admin@feedforward.org',
            password='Admin@123',
            role='donor',
            phone='9000000000',
            address='FeedForward HQ, Chennai',
        )

        # Demo donor (the one recruiters log in as first)
        user_demo = User.objects.create_user(
            username='user_demo',
            email='userdemo@gmail.com',
            password='User@123',
            role='donor',
            phone='9876500001',
            address='5 Rajiv Gandhi Salai, Chennai - 600119',
            first_name='Demo',
            last_name='Donor',
        )

        # Extra donors with realistic Indian names
        ramesh = User.objects.create_user(
            username='ramesh_foods',
            email='ramesh.k@gmail.com',
            password='Demo@1234',
            role='donor',
            phone='9876543210',
            address='12 Anna Nagar West, Chennai - 600040',
            first_name='Ramesh',
            last_name='Kumar',
        )

        priya = User.objects.create_user(
            username='priya_kitchen',
            email='priya.sharma@outlook.com',
            password='Demo@1234',
            role='donor',
            phone='9876543211',
            address='45 T Nagar, Chennai - 600017',
            first_name='Priya',
            last_name='Sharma',
        )

        suresh = User.objects.create_user(
            username='suresh_caterers',
            email='suresh.caterers@gmail.com',
            password='Demo@1234',
            role='donor',
            phone='9876543215',
            address='88 Mylapore, Chennai - 600004',
            first_name='Suresh',
            last_name='Naidu',
        )

        # NGO accounts
        hope = User.objects.create_user(
            username='hope_ngo',
            email='contact@hopefoundation.org',
            password='Demo@1234',
            role='ngo',
            phone='9876543212',
            address='78 Adyar Main Road, Chennai - 600020',
            organization_name='Hope Foundation',
            first_name='Ananya',
            last_name='Rao',
        )

        feed_india = User.objects.create_user(
            username='feed_india',
            email='info@feedindia.org',
            password='Demo@1234',
            role='ngo',
            phone='9876543213',
            address='23 Velachery Main Road, Chennai - 600042',
            organization_name='Feed India Trust',
            first_name='Vikram',
            last_name='Menon',
        )

        self.stdout.write(f'Created {User.objects.count()} users.')
        return {
            'admin': admin,
            'user_demo': user_demo,
            'ramesh': ramesh,
            'priya': priya,
            'suresh': suresh,
            'hope': hope,
            'feed_india': feed_india,
        }

    def _create_food_listings(self, u):
        now = timezone.now()

        listings = [
            # ── Available listings ───────────────────────────────────
            Food(
                donor=u['user_demo'],
                food_name='Veg Biryani',
                description='Freshly cooked Hyderabadi-style biryani. No onion, no garlic. Packaged in containers.',
                quantity=25,
                food_type='veg',
                prepared_time=now - timedelta(hours=2),
                expiry_time=now + timedelta(hours=6),
                pickup_location='5 Rajiv Gandhi Salai, Chennai - 600119',
                status='available',
            ),
            Food(
                donor=u['ramesh'],
                food_name='Chapati & Dal Tadka',
                description='30 chapatis with dal. Good for lunch distribution.',
                quantity=30,
                food_type='veg',
                prepared_time=now - timedelta(hours=1),
                expiry_time=now + timedelta(hours=5),
                pickup_location='12 Anna Nagar West, Chennai - 600040',
                status='available',
            ),
            Food(
                donor=u['priya'],
                food_name='Sandwich Platter',
                description='Assorted veg sandwiches. Sealed in cling wrap. Allergen: wheat.',
                quantity=40,
                food_type='veg',
                prepared_time=now - timedelta(minutes=90),
                expiry_time=now + timedelta(hours=4),
                pickup_location='45 T Nagar, Chennai - 600017',
                status='available',
            ),
            Food(
                donor=u['suresh'],
                food_name='Chicken Biryani',
                description='Wedding catering leftovers. Well-packed. Approximately 15 full plates.',
                quantity=15,
                food_type='non-veg',
                prepared_time=now - timedelta(hours=3),
                expiry_time=now + timedelta(hours=5),
                pickup_location='88 Mylapore, Chennai - 600004',
                status='available',
            ),
            Food(
                donor=u['ramesh'],
                food_name='Paneer Butter Masala + Rice',
                description='Restaurant-grade paneer curry with steamed rice. Packed separately.',
                quantity=12,
                food_type='veg',
                prepared_time=now - timedelta(hours=1, minutes=30),
                expiry_time=now + timedelta(hours=6),
                pickup_location='12 Anna Nagar West, Chennai - 600040',
                status='available',
            ),

            # ── Requested listing ────────────────────────────────────
            Food(
                donor=u['priya'],
                food_name='Mixed Vegetable Pulao',
                description='Office event leftovers. Around 50 portions. Completely veg.',
                quantity=50,
                food_type='veg',
                prepared_time=now - timedelta(hours=4),
                expiry_time=now + timedelta(hours=4),
                pickup_location='45 T Nagar, Chennai - 600017',
                status='requested',
            ),

            # ── Donated (completed) listings ─────────────────────────
            Food(
                donor=u['suresh'],
                food_name='Idli & Sambar',
                description='Morning temple prasad — 100 idlis with sambar and chutney.',
                quantity=100,
                food_type='veg',
                prepared_time=now - timedelta(hours=8),
                expiry_time=now - timedelta(hours=1),
                pickup_location='88 Mylapore, Chennai - 600004',
                status='donated',
            ),
            Food(
                donor=u['user_demo'],
                food_name='Mutton Curry',
                description='Home-cooked mutton curry from a family event.',
                quantity=8,
                food_type='non-veg',
                prepared_time=now - timedelta(hours=10),
                expiry_time=now - timedelta(hours=2),
                pickup_location='5 Rajiv Gandhi Salai, Chennai - 600119',
                status='donated',
            ),
        ]

        Food.objects.bulk_create(listings)
        self.stdout.write(f'Created {Food.objects.count()} food listings.')
        return Food.objects.all()

    def _create_requests(self, u, foods):
        # Grab specific listings by name for linking to requests
        pulao = Food.objects.get(food_name='Mixed Vegetable Pulao')
        idli = Food.objects.get(food_name='Idli & Sambar')
        mutton = Food.objects.get(food_name='Mutton Curry')

        requests_data = [
            # Pending request (matches the 'requested' food above)
            FoodRequest(
                food=pulao,
                ngo=u['hope'],
                status='pending',
                note='Can pick up between 5 PM and 7 PM today. Have our own vehicle.',
            ),
            # Completed (accepted) requests for the donated foods
            FoodRequest(
                food=idli,
                ngo=u['hope'],
                status='accepted',
                note='Will send 2 volunteers. Please keep near entrance.',
            ),
            FoodRequest(
                food=mutton,
                ngo=u['feed_india'],
                status='accepted',
                note='Collecting at 8 PM. Thank you!',
            ),
        ]

        FoodRequest.objects.bulk_create(requests_data)
        self.stdout.write(f'Created {FoodRequest.objects.count()} food requests.')
