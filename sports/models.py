from django.db import models
from django.db import models
from django.core.exceptions import ObjectDoesNotExist

class Participant(models.Model):
    registration_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.registration_number})"

class EventSelection(models.Model):
    reg_no = models.CharField(max_length=20, null=False, blank=False)  
    participant_name = models.CharField(max_length=255, default="")  
    events = models.TextField(default="")  
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        """Automatically fetch participant name before saving."""
        if not self.participant_name:  # Only fetch if participant_name is empty
            try:
                participant = Participant.objects.get(registration_number=self.reg_no)
                self.participant_name = participant.name
            except ObjectDoesNotExist:
                self.participant_name = "Unknown"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.participant_name} ({self.reg_no})"

class RunningStats(models.Model):  # Ensure you're using this name in views
    participant_name = models.CharField(max_length=100)
    chest_no = models.CharField(max_length=10)
    position = models.IntegerField()
    event_category = models.CharField(max_length=50, default="unknown")  # Default added

    def __str__(self):
        return f"{self.participant_name} - {self.event_category} - {self.position}"

class JumpingResult(models.Model):
    participant_name = models.CharField(max_length=100)
    chest_no = models.CharField(max_length=10)
    best_attempt = models.FloatField()
    event_category = models.CharField(max_length=50, default="unknown")  # Default added

    def __str__(self):
        return f"{self.participant_name} - {self.event_category} - {self.best_attempt}m"

class ThrowingResult(models.Model):
    participant_name = models.CharField(max_length=100)
    chest_no = models.CharField(max_length=10)
    best_throw = models.FloatField()
    event_category = models.CharField(max_length=50, default="unknown")  # Default added
    
from django.db import models
from django.contrib.auth.models import AbstractBaseUser,BaseUserManager
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

class StudentLoginManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email is required")
        email = self.normalize_email(email)
        extra_fields.setdefault("is_active", True)  # Ensure user is active
        user = self.model(email=email, **extra_fields)
        user.set_password(password)  # ✅ Hash password
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_admin", True)
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)  # ✅ Required for superusers

        # Ensure `dob` has a default value if not provided
        if "dob" not in extra_fields or not extra_fields["dob"]:
            extra_fields["dob"] = "2000-01-01"  # Default date of birth

        return self.create_user(email, password, **extra_fields)


class UserProfile(AbstractBaseUser, PermissionsMixin):  # ✅ Add PermissionsMixin
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    dob = models.DateField()
    gender = models.CharField(max_length=10, choices=[("male", "Male"), ("female", "Female")])
    department = models.CharField(max_length=100)
    regno = models.CharField(max_length=20, unique=True, null=True, blank=True)
    age = models.IntegerField(null=True, blank=True)

    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)  # ✅ Required for Django admin
    is_superuser = models.BooleanField(default=False)  # ✅ Required for superusers

    objects = StudentLoginManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name"]

    def __str__(self):
        return self.name

    def get_full_name(self):
        return self.name  # ✅ Return full name

    def get_short_name(self):
        return self.name.split()[0]  # ✅ Return first name

from django.db import models

class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)  # Store Team Name

    def __str__(self):
        return self.name

class Player(models.Model):
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="players")  # Link player to a team
    name = models.CharField(max_length=100)  # Store Player Name
    role = models.CharField(max_length=50, blank=True, null=True)  # Store role (Captain, Wicketkeeper)

    def __str__(self):
        return f"{self.name} - {self.role} ({self.team.name})"
from django.db import models

from django.db import models
from django.db import models

class Match(models.Model):
    league = models.CharField(max_length=100)
    match_info = models.CharField(max_length=255)
    team1_name = models.CharField(max_length=100)
    team1_score = models.IntegerField(default=0)
    team2_name = models.CharField(max_length=100)
    team2_score = models.IntegerField(default=0)
    goal_scorer_1 = models.TextField(blank=True, null=True)  # 🟢 Check field names
    goal_scorer_2 = models.TextField(blank=True, null=True)  # 🟢 Check field names
    match_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.team1_name} vs {self.team2_name} ({self.team1_score} - {self.team2_score})"
from django.db import models
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.db import models
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Modelsfrom django.db import models

class CricketTeam(models.Model):
    name = models.CharField(max_length=255, unique=True)

class CricketPlayer(models.Model):
    regno = models.CharField(max_length=20, unique=True)  # Ensure each player has a unique regno
    name = models.CharField(max_length=255)
    team = models.ForeignKey(CricketTeam, on_delete=models.CASCADE, related_name="players")
    role = models.CharField(max_length=50, default="N/A")

class CricketMatch(models.Model):
    team_a = models.ForeignKey(CricketTeam, related_name='team_a', on_delete=models.CASCADE)
    team_b = models.ForeignKey(CricketTeam, related_name='team_b', on_delete=models.CASCADE)
    striker = models.ForeignKey(CricketPlayer, related_name='striker', on_delete=models.CASCADE)
    non_striker = models.ForeignKey(CricketPlayer, related_name='non_striker', on_delete=models.CASCADE)
    bowler = models.ForeignKey(CricketPlayer, related_name='bowler', on_delete=models.CASCADE)
    batting_team = models.ForeignKey(CricketTeam, related_name='batting_team', on_delete=models.CASCADE)
    bowling_team = models.ForeignKey(CricketTeam, related_name='bowling_team', on_delete=models.CASCADE)
    over_number = models.IntegerField(default=1)
    match_status = models.CharField(max_length=255, choices=[('ONGOING', 'Ongoing'), ('COMPLETED', 'Completed')], default='ONGOING')

    def __str__(self):
        return f"Match: {self.team_a.name} vs {self.team_b.name} - {self.match_status}"  # ✅ Fix: Show actual names


# ✅ Innings Model (Linked to CricketMatch)

class Innings(models.Model):
    match = models.ForeignKey(CricketMatch, on_delete=models.CASCADE)  # Link to CricketMatch

    # ✅ Automatically get the batting and bowling teams from CricketMatch
    batting_team = models.ForeignKey(CricketTeam, on_delete=models.CASCADE, related_name='batting_innings')
    bowling_team = models.ForeignKey(CricketTeam, on_delete=models.CASCADE, related_name='bowling_innings')

    total_runs = models.IntegerField(default=0)
    total_wickets = models.IntegerField(default=0)
    overs = models.DecimalField(max_digits=4, decimal_places=1, default=0.0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Innings: {self.match} - {self.batting_team} vs {self.bowling_team}"
