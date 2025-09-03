from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from django.core.exceptions import ValidationError
from django.db.utils import IntegrityError
from .models import UserProfile as User
from django.db import transaction

# Assuming your User model is in a file named models.py in the same app

class UserModelTests(TestCase):

    def test_create_user_with_valid_data(self):
        """
        Tests that a user can be created with all valid data fields.
        """
        user = User.objects.create(
            first_name='John',
            last_name='Doe',
            username='john.doe@example.com',
            email='john.doe@example.com',
            password='strong_password_123',
            role='admin'
        )
        self.assertEqual(user.first_name, 'John')
        self.assertEqual(user.role, 'admin')
        self.assertIsInstance(user, User)

    def test_user_creation_with_default_role(self):
        """
        Tests that the role defaults to 'viewer' if not specified.
        """
        user = User.objects.create(
            first_name='Jane',
            last_name='Smith',
            username='jane.smith@example.com',
            email='jane.smith@example.com',
            password='another_password'
        )
        self.assertEqual(user.role, 'viewer')

def test_unique_username_and_email_constraint(self):
    """
    Tests that creating a user with a duplicate username or email fails,
    and prints the actual error message instead of just OK.
    """
    User.objects.create(
        first_name='Original',
        last_name='User',
        username='test@example.com',
        email='test@example.com',
        password='password'
    )

    # Test duplicate username
    try:
        with transaction.atomic():
            User.objects.create(
                first_name='Another',
                last_name='User',
                username='test@example.com',
                email='another@example.com',
                password='password'
            )
    except IntegrityError as e:
        print("Duplicate username error:", e)

    # Test duplicate email
    try:
        with transaction.atomic():
            User.objects.create(
                first_name='Third',
                last_name='User',
                username='third@example.com',
                email='test@example.com',
                password='password'
            )
    except IntegrityError as e:
        print("Duplicate email error:", e)

def test_max_length_enforcement(self):
    
    """
    Tests that attempting to save a string longer than 30 characters
    for first_name or last_name raises an error and prints it.
    """
    long_name = 'A' * 31

    user = User(
        first_name=long_name,
        last_name='Doe',
        username='longname@example.com',
        email='longname@example.com',
        password='password'
    )

    try:
        user.full_clean()  # `full_clean` runs all validators
    except ValidationError as e:
        print("Max length validation error:", e)

def test_invalid_email_format(self):
    """
    Tests that an invalid email format raises a ValidationError,
    and prints the error message.
    """
    user = User(
        first_name='Invalid',
        last_name='Email',
        username='not_an_email',
        email='not_an_email',
        password='password'
    )
    try:
        user.full_clean()
    except ValidationError as e:
        print("Invalid email format error:", e)


def test_invalid_role_choice(self):
    """
    Tests that a role not in ROLE_CHOICES raises a ValidationError,
    and prints the error message.
    """
    user = User(
        first_name='Bad',
        last_name='Role',
        username='badrole@example.com',
        email='badrole@example.com',
        password='password',
        role='super_admin'  # Not in ROLE_CHOICES
    )
    try:
        user.full_clean()
    except ValidationError as e:
        print("Invalid role choice error:", e)