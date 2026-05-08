from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.http import JsonResponse
import json
from .models import EventSelection 
from django.views.decorators.csrf import csrf_exempt
import json
from .models import RunningStats, JumpingResult, ThrowingResult  # Move imports here

 # Import the model

def competition(request):
    return render(request, 'competition.html')
def index(request):
    return render(request, 'index.html')
def admin(request):
    return render(request, 'admin.html')
from django.shortcuts import render

def football_manager_view(request):
    return render(request, 'football_manager.html')  # Ensure this matches the actual filename

def result(request):
    return render(request, 'result.html')

def team(request):
    return render(request, 'team.html')

def strik(request):
    return render(request, 'strik.html')

def manager(request):
    return render(request, 'manger.html')
def team(request):
    return render(request, 'team.html')
def stats(request):
    return render(request, 'footballstats.html')
def statsdisplay(request):
    return render(request, 'display.html')
def scoring(request):
    return render(request, 'scoring.html')

def fetch_participants(request):
    """Fetch participants based on selected event category."""
    category = request.GET.get("category", "")
    
    # Filter participants based on the event category
    participants = EventSelection.objects.filter(events__icontains=category).values("id", "participant_name")
    
    return JsonResponse(list(participants), safe=False)  # Convert to JSON response

def loginpage(request):
    return render(request, 'loginpage.html')
from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse
from .models import EventSelection, UserProfile  # Import UserProfile
from django.http import JsonResponse
from django.shortcuts import render
from .models import Participant  # Correct import statement

def get_participant_name(request):
    reg_no = request.GET.get("reg_no")

    if reg_no:
        try:
            user = UserProfile.objects.get(regno=reg_no)
            return JsonResponse({"success": True, "name": user.name})
        except UserProfile.DoesNotExist:
            return JsonResponse({"success": False, "message": "Registration number not found."})

    return JsonResponse({"success": False, "message": "Invalid request."})



def eventregister(request):
    if request.method == "POST":  
        reg_no = request.POST.get("reg_no")  # Get Registration Number
        participant_name = request.POST.get("participant_name")  # Get Name
        events = request.POST.get("selected_events")  # Get selected events (comma-separated)

        # Fetch participant name if not provided
        if not participant_name and reg_no:
            try:
                user = UserProfile.objects.get(regno=reg_no)  
                participant_name = user.name  # Auto-fill name from UserProfile
            except UserProfile.DoesNotExist:
                return HttpResponse("Registration number not found", status=400)

        # Ensure required fields are present
        if reg_no and participant_name and events:  
            EventSelection.objects.create(
                reg_no=reg_no,
                participant_name=participant_name,
                events=events
            )
            return redirect('eventregister')  # Reload page after saving

        return HttpResponse("Missing required fields", status=400)

    events = EventSelection.objects.all()  # Fetch all saved events
    return render(request, 'eventregister.html', {'events': events})

def race_results(request):
    """ Render the race results entry page """
    return render(request, 'result.html')
  # Ensure correct model imports
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import RunningStats, JumpingResult, ThrowingResult  # Ensure correct model imports

@csrf_exempt  # For testing only
def submit_race_results(request):
    if request.method == "POST":
        try:
            print("Raw Request Data:", request.body)  # Debugging

            data = json.loads(request.body)  # Parse incoming JSON
            print("Parsed Data:", data)  # Debugging

            if not data:
                return JsonResponse({"status": "error", "message": "No data received"}, status=400)

            event_category = data.get("event_category", "unknown")
            participants = data.get("participants", [])  # Get participant list safely

            if not participants:
                return JsonResponse({"status": "error", "message": "No participants found"}, status=400)

            for participant in participants:
                print("Processing:", participant)  # Debugging

                chest_no = participant.get("chest_no", "Unknown")
                participant_name = participant.get("participant_name", "Unknown")  # Ensure name exists

                if event_category in ["100m", "200m", "400m"]:  # Running Event
                    RunningStats.objects.create(
                        participant_name=participant_name,  
                        chest_no=chest_no,
                        position=participant.get("position", 0),  # Default to 0 if missing
                        event_category=event_category
                    )
                elif event_category in ["highjump", "longjump"]:  # Jumping Event
                    JumpingResult.objects.create(
                        participant_name=participant_name,
                        chest_no=chest_no,
                        best_attempt=participant.get("best_attempt", 0.0),  # Use best_attempt
                        event_category=event_category
                    )
                elif event_category in ["shotput", "discus", "javelin"]:  # Throwing Event
                    ThrowingResult.objects.create(
                        participant_name=participant_name,
                        chest_no=chest_no,
                        best_throw=participant.get("best_throw", 0.0),  # Use best_throw
                        event_category=event_category
                    )

            return JsonResponse({"status": "success", "message": "Results saved successfully!"})

        except Exception as e:
            print("Error:", str(e))  # Debugging
            return JsonResponse({"status": "error", "message": str(e)}, status=500)

    return JsonResponse({"status": "error", "message": "Invalid request"}, status=400)



from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from sports.models import UserProfile

@csrf_exempt
def register(request):
    if request.method == "POST":
        try:
            # Handle JSON or form data
            if request.content_type == "application/json":
                data = json.loads(request.body)
            else:
                data = request.POST

            # Extract data
            name = data.get("name")
            gender = data.get("gender")
            dob = data.get("dob")
            age = data.get("age")
            department = data.get("department")
            regno = data.get("regno")
            email = data.get("email")
            password = data.get("password")

            # Validate if email already exists
            if UserProfile.objects.filter(email=email).exists():
                messages.error(request, "Email already exists!")  # ✅ Show error message
                return redirect("register")  # Redirect back to registration page

            # Create user with hashed password
            user = UserProfile.objects.create(
                name=name, gender=gender, dob=dob, age=age,
                department=department, regno=regno, email=email
            )
            user.set_password(password)  # ✅ Hash password before saving
            user.save()

            messages.success(request, "Registration successful!")  # ✅ Success message
            return redirect("loginpage")  # ✅ Redirect to login page after successful registration

        except json.JSONDecodeError:
            messages.error(request, "Invalid JSON data!")  # ✅ Error message
            return redirect("register")

    return render(request, "register.html")  # ✅ Show registration form
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
@csrf_exempt
def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        
        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)

            # Redirect admin users to the admin panel
            if user.is_superuser:
                return redirect("index")  # Admin Panel URL (Django's default)
            
            # Redirect regular users to home or any other page
            return redirect("team")  # Redirect to home page (or any page for regular users)

        else:
            return render(request, "loginpage.html", {"error": "Invalid email or password"})
    
    return render(request, "loginpage.html")

def getplayername(request):
    regno = request.GET.get('regno', '')  # Fetch regno instead of phone
    try:
        user = UserProfile.objects.get(regno=regno)  # Search using regno
        return JsonResponse({'success': True, 'name': user.name})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False})

import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Team ,Player # Ensure this model exists

@csrf_exempt  # Remove this in production and use CSRF token instead
def register_team(request):
    if request.method == "POST":
        try:
            # ✅ Parse JSON data
            data = json.loads(request.body)
            team_name = data.get("teamName", "").strip()  # Get and strip whitespace

            # ✅ Validate input
            if not team_name:
                return JsonResponse({"success": False, "message": "Team name is required."})

            # ✅ Check if the team already exists
            existing_team = Team.objects.filter(name=team_name).first()
            if existing_team:
                return JsonResponse({
                    "success": False,
                    "message": f"Team '{team_name}' already exists.",
                    "team_id": existing_team.id
                })

            # ✅ Create a new team in the database
            team = Team.objects.create(name=team_name)

            print(f"✅ Team '{team.name}' registered successfully!")  # Debugging in console

            return JsonResponse({
                "success": True,
                "team_name": team.name,
                "team_id": team.id
            })

        except json.JSONDecodeError:
            return JsonResponse({"success": False, "message": "Invalid JSON format."})
        except Exception as e:
            print(f"❌ Error in register_team: {str(e)}")  # Debugging error
            return JsonResponse({"success": False, "message": "An error occurred while registering the team."})

    return JsonResponse({"success": False, "message": "Invalid request method."})
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt 
def register_player(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            team_name = data.get("teamName", "").strip()
            player_name = data.get("playerName", "").strip()
            role = data.get("role", None)

            print("Received team name:", team_name)  # Debugging
            print("Received player name:", player_name)  # Debugging

            if not team_name or not player_name:
                return JsonResponse({"success": False, "message": "Team name and player name are required."})

            team = Team.objects.filter(name=team_name).first()  # Returns None if not found

            if not team:
                return JsonResponse({"success": False, "message": "Team not found. Please register the team first."})

            player = Player.objects.create(team=team, name=player_name, role=role)
            return JsonResponse({"success": True, "player_id": player.id})

        except Exception as e:
            print("Error in register_player:", str(e))  # Debugging error
            return JsonResponse({"success": False, "message": "An error occurred while registering the player."})

    return JsonResponse({"success": False, "message": "Invalid request method."})

def home_view(request):
    return render(request, 'home.html')  # Make sure 'home.html' exists
from django.shortcuts import render, redirect
from .models import Match
from django.shortcuts import render, redirect
from .models import Match
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Match
from django.shortcuts import render, redirect
from django.http import JsonResponse
import json
from django.http import JsonResponse
from .models import Match

def match_input(request):
    if request.method == "POST":
        # ✅ Debugging: Print received data
        print("📨 Received POST request with data:", request.POST)

        league = request.POST.get('league')
        match_info = request.POST.get('matchInfo')
        team1_name = request.POST.get('team1')
        team1_score = request.POST.get('score1')
        team2_name = request.POST.get('team2')
        team2_score = request.POST.get('score2')
        goal_scorer_1 = request.POST.get('goal_scorer_1')
        goal_scorer_2 = request.POST.get('goal_scorer_2')

        # ✅ Ensure all values are received
        if not all([league, match_info, team1_name, team2_name]):
            return JsonResponse({'error': 'Missing required fields'}, status=400)

        try:
            # ✅ Convert scores to integers
            team1_score = int(team1_score) if team1_score else 0
            team2_score = int(team2_score) if team2_score else 0

            # ✅ Save to database
            match = Match.objects.create(
                league=league,
                match_info=match_info,
                team1_name=team1_name,
                team1_score=team1_score,
                team2_name=team2_name,
                team2_score=team2_score,
                goal_scorer_1=goal_scorer_1,
                goal_scorer_2=goal_scorer_2
            )

            print("✅ Match saved successfully!")  # Debugging
            return JsonResponse({'message': 'Match saved successfully!', 'match_id': match.id})
        
        except Exception as e:
            print(f"❌ Error saving match: {e}")  # Debugging
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Invalid request'}, status=400)

def match_list(request):
    matches = Match.objects.all().order_by('-id')  # Order by newest match first
    return render(request, 'match_list.html', {'matches': matches})

@csrf_exempt

def register_cricket_team(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        team_name = data.get('teamName')
        if not team_name:
            return JsonResponse({'success': False, 'message': 'Team name is required'})
        
        team, created = CricketTeam.objects.get_or_create(name=team_name)
        if created:
            return JsonResponse({'success': True, 'team_name': team.name})
        else:
            return JsonResponse({'success': False, 'message': 'Team already exists'})
from .models import CricketPlayer,CricketTeam

from django.views.decorators.csrf import csrf_exempt
from .models import CricketTeam, CricketPlayer
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import CricketTeam, CricketPlayer

@csrf_exempt
def register_cricket_player(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        team_name = data.get('teamName')
        player_name = data.get('playerName')
        regno = data.get('regno')
        role = data.get('role', 'N/A')

        if not team_name or not player_name or not regno:
            return JsonResponse({'success': False, 'message': 'All fields are required'})

        # Ensure the team exists
        team, created = CricketTeam.objects.get_or_create(name=team_name)

        # Ensure player is created with a valid team
        player, created = CricketPlayer.objects.get_or_create(regno=regno, defaults={'name': player_name, 'team': team, 'role': role})

        if not created:  # If player exists, update details
            player.name = player_name
            player.team = team
            player.role = role
            player.save()
            message = 'Player details updated successfully'
        else:
            message = 'Player registered successfully'

        # Get all players from the team
        players = CricketPlayer.objects.filter(team=team).values('name', 'role')

        return JsonResponse({'success': True, 'message': message, 'players': list(players)})

    return JsonResponse({'success': False, 'message': 'Invalid request'}, status=400)

def getplayername(request):
    regno = request.GET.get('regno', '')  # Fetch regno instead of phone
    try:
        user = UserProfile.objects.get(regno=regno)  # Search using regno
        return JsonResponse({'success': True, 'name': user.name})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False})
# views.py
from django.http import JsonResponse
from .models import CricketTeam, CricketPlayer

def get_teams(request):
    teams = CricketTeam.objects.all().values("id", "name")
    if not teams:
        return JsonResponse({"error": "No teams found!"}, status=400)

    return JsonResponse({"teams": list(teams)})
from django.http import JsonResponse
from .models import CricketTeam, CricketPlayer

def get_teams(request):
    teams = CricketTeam.objects.all()
    team_data = [{'id': team.id, 'name': team.name} for team in teams]
    return JsonResponse({'teams': team_data})
from django.http import JsonResponse
from .models import CricketTeam, CricketPlayer
from django.http import JsonResponse
from sports.models import CricketTeam, CricketPlayer

def get_cricket_players(request):
    team_a_id = request.GET.get('team_a')
    team_b_id = request.GET.get('team_b')

    # Validate input team IDs
    if not team_a_id or not team_b_id:
        return JsonResponse({'error': 'Both team IDs are required'}, status=400)

    # Ensure IDs are integers before querying the database
    try:
        team_a_id = int(team_a_id)
        team_b_id = int(team_b_id)
    except (TypeError, ValueError):
        return JsonResponse({'error': 'Invalid team ID format'}, status=400)

    try:
        team_a = CricketTeam.objects.get(id=team_a_id)
        team_b = CricketTeam.objects.get(id=team_b_id)
    except CricketTeam.DoesNotExist:
        return JsonResponse({'error': 'Invalid team IDs provided'}, status=400)

    # Fetch players for both teams
    team_a_players = CricketPlayer.objects.filter(team=team_a)
    team_b_players = CricketPlayer.objects.filter(team=team_b)

    # Categorize players by role (case-insensitive)
    team_a_batsmen = list(team_a_players.filter(role__iexact='Batsman').values('id', 'name'))
    team_b_bowlers = list(team_b_players.filter(role__iexact='Bowler').values('id', 'name'))

    return JsonResponse({
        'teamA': {'Batsman': team_a_batsmen},
        'teamB': {'Bowler': team_b_bowlers},
    })
from django.http import JsonResponse
from sports.models import CricketMatch, CricketTeam, CricketPlayer

from django.shortcuts import redirect
from django.http import JsonResponse
from sports.models import CricketMatch, CricketTeam, CricketPlayer
from django.http import JsonResponse
from sports.models import CricketMatch, CricketTeam, CricketPlayer

def match_setup(request):
    if request.method == "POST":
        team_a_id = request.POST.get("team_a")
        team_b_id = request.POST.get("team_b")
        striker_id = request.POST.get("striker")
        non_striker_id = request.POST.get("non_striker")
        bowler_id = request.POST.get("bowler")

        print(f"📌 Received Team A ID: {team_a_id}, Team B ID: {team_b_id}")
        print(f"📌 Striker ID: {striker_id}, Non-Striker ID: {non_striker_id}, Bowler ID: {bowler_id}")

        # ✅ Fetch Teams
        try:
            team_a = CricketTeam.objects.get(id=team_a_id)
            team_b = CricketTeam.objects.get(id=team_b_id)
        except CricketTeam.DoesNotExist:
            print("❌ Error: One or both teams do not exist!")
            return JsonResponse({"success": False, "message": "One or both teams do not exist!"})

        # ✅ Fetch Players
        try:
            striker = CricketPlayer.objects.get(id=striker_id)
            non_striker = CricketPlayer.objects.get(id=non_striker_id)
            bowler = CricketPlayer.objects.get(id=bowler_id)
        except CricketPlayer.DoesNotExist:
            print("❌ Error: One or more players do not exist!")
            return JsonResponse({"success": False, "message": "One or more players do not exist!"})

        # ✅ Create Match Entry
        match = CricketMatch.objects.create(
            team_a=team_a,
            team_b=team_b,
            striker=striker,
            non_striker=non_striker,
            bowler=bowler,
            batting_team=team_a,  # Assuming Team A bats first
            bowling_team=team_b,
        )

        print(f"✅ Match Created: {match}")

        return JsonResponse({
            "success": True,
            "match_id": match.id,
            "striker": striker.id,  # ✅ Add striker ID
            "non_striker": non_striker.id,  # ✅ Add non-striker ID
            "bowler": bowler.id,  # ✅ Add bowler ID
            "message": "Match setup successful!"
        })

    return JsonResponse({"success": False, "message": "Invalid request method!"})
from django.shortcuts import render
from sports.models import CricketMatch
from django.shortcuts import render, get_object_or_404
from django.shortcuts import render, get_object_or_404

from django.shortcuts import render, get_object_or_404
from .models import CricketMatch, CricketPlayer  # Replace with your actual models

def score_page(request, match_id):
    # Fetch the match object
    match = get_object_or_404(CricketMatch, id=match_id)

    # Fetch available batsmen (players who are not currently batting)
    available_batsmen = CricketPlayer.objects.filter(
        team=match.team, is_available=True
    ).exclude(id__in=[match.striker.id, match.non_striker.id])

    # Fetch available bowlers (players who are eligible to bowl)
    available_bowlers = CricketPlayer.objects.filter(
        team=match.team, is_bowler=True, is_available=True
    ).exclude(id=match.bowler.id)

    # Debugging: Print values to check data retrieval
    print("Match ID:", match.id)
    print("Striker:", match.striker.name if match.striker else "None")
    print("Non-Striker:", match.non_striker.name if match.non_striker else "None")
    print("Bowler:", match.bowler.name if match.bowler else "None")
    print("Available Batsmen:", [player.name for player in available_batsmen])
    print("Available Bowlers:", [player.name for player in available_bowlers])

    # Pass data to the template
    context = {
        "match": match,
        "striker": match.striker.name if match.striker else "Unknown",
        "non_striker": match.non_striker.name if match.non_striker else "Unknown",
        "bowler": match.bowler.name if match.bowler else "Unknown",
        "available_batsmen": available_batsmen,  # Pass available batsmen to the template
        "available_bowlers": available_bowlers,  # Pass available bowlers to the template
    }

    return render(request, "scoring.html", context)
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from sports.models import CricketMatch, CricketPlayer
import json
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt#cricketmodule

def update_batsman(request, match_id):
    match = get_object_or_404(CricketMatch, id=match_id)

    if request.method == "POST":
        try:
            data = json.loads(request.body)
            new_batsman_id = data.get("new_batsman_id")

            # Get the new batsman object
            new_batsman = get_object_or_404(CricketPlayer, id=new_batsman_id)

            # Update the striker
            match.striker = new_batsman
            match.save()

            # Debugging: Check if the striker is updated
            print(f"New Striker: {match.striker.name}")

            return JsonResponse({"success": True, "new_striker": match.striker.name})
        except Exception as e:
            print("Error updating batsman:", str(e))
            return JsonResponse({"error": "Failed to update batsman"}, status=400)

    return JsonResponse({"error": "Invalid request"}, status=400)
    
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from sports.models import CricketMatch, CricketPlayer
import json
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from sports.models import CricketMatch, CricketPlayer

def score_page(request, match_id):
    # Fetch the match object
    match = get_object_or_404(CricketMatch, id=match_id)

    # Get the batting and bowling teams
    batting_team = match.batting_team
    bowling_team = match.bowling_team

    # Get available batsmen (excluding striker & non-striker)
    available_batsmen = CricketPlayer.objects.filter(team=batting_team).exclude(
        id__in=[match.striker.id, match.non_striker.id]
    )

    # Get available bowlers (excluding current bowler)
    available_bowlers = CricketPlayer.objects.filter(team=bowling_team).exclude(
        id=match.bowler.id
    )

    # Debugging Output
    print("Match ID:", match.id)
    print("Striker:", match.striker.name if match.striker else "None")
    print("Non-Striker:", match.non_striker.name if match.non_striker else "None")
    print("Bowler:", match.bowler.name if match.bowler else "None")
    print("Available Batsmen:", [player.name for player in available_batsmen])
    print("Available Bowlers:", [player.name for player in available_bowlers])

    # Pass data to the template
    context = {
        "match": match,
        "striker": match.striker.name if match.striker else "Unknown",
        "non_striker": match.non_striker.name if match.non_striker else "Unknown",
        "bowler": match.bowler.name if match.bowler else "Unknown",
        "available_batsmen": available_batsmen,  # Pass available batsmen to the template
        "available_bowlers": available_bowlers,  # Pass available bowlers to the template
    }

    return render(request, "scoring.html", context)

from django.shortcuts import render, get_object_or_404
from .models import Match

from django.shortcuts import render, get_object_or_404
from .models import Match

def match_detail(request, match_id):
    # Get the match object or return a 404 if not found
    match = get_object_or_404(Match, id=match_id)
    
    # Convert text fields to lists if they contain data
    goal_scorers_1 = match.goal_scorer_1.split('\n') if match.goal_scorer_1 else []
    goal_scorers_2 = match.goal_scorer_2.split('\n') if match.goal_scorer_2 else []
    
    # Create context dictionary with all required data
    context = {
        'match': match,
        'goal_scorers_1': goal_scorers_1,
        'goal_scorers_2': goal_scorers_2,
    }
    
    return render(request, 'match_detail.html', context)
def match_list(request):#list matchstats
    matches = Match.objects.all().order_by('-match_date')  # Most recent first
    return render(request, 'match_list.html', {'matches': matches})
# In your views.py
from django.shortcuts import render
from .models import RunningStats

from django.shortcuts import render
from .models import RunningStats



from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
import json
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Match, Player

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
import json
from .models import CricketMatch, CricketPlayer

@csrf_exempt
def update_bowler(request, match_id):
    # Retrieve the match instance or return a 404 error if not found
    match = get_object_or_404(CricketMatch, id=match_id)

    if request.method == "POST":
        try:
            # Parse the JSON data from the request body
            data = json.loads(request.body)
            new_bowler_id = data.get("new_bowler_id")

            # Validate that the new_bowler_id is provided
            if not new_bowler_id:
                return JsonResponse({"error": "No bowler ID provided"}, status=400)

            # Retrieve the new bowler instance or return a 404 error if not found
            new_bowler = get_object_or_404(CricketPlayer, id=new_bowler_id)

            # Update the bowler for the match
            match.bowler = new_bowler
            match.save()

            # Return a success response with the new bowler's name
            return JsonResponse({"success": True, "new_bowler": match.bowler.name})
        except json.JSONDecodeError:
            # Handle JSON decoding errors
            return JsonResponse({"error": "Invalid JSON data"}, status=400)
        except Exception as e:
            # Handle any other exceptions and log the error message
            print("Error updating bowler:", str(e))
            return JsonResponse({"error": "Failed to update bowler"}, status=400)

    # Return an error response for non-POST requests
    return JsonResponse({"error": "Invalid request method"}, status=405)


def results(request):
    # Get all results from different categories
    running_results = RunningStats.objects.all().order_by('position')
    jumping_results = JumpingResult.objects.all().order_by('-best_attempt')  # Higher is better
    throwing_results = ThrowingResult.objects.all().order_by('-best_throw')  # Higher is better
    
    context = {
        'running_results': running_results,
        'jumping_results': jumping_results,
        'throwing_results': throwing_results,
    }
    
    return render(request, 'results.html', context)

import json
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import CricketMatch, Innings  # Ensure correct model import

import json
from sports.models import CricketMatch, Innings, CricketTeam, CricketPlayer
from django.shortcuts import redirect

def save_innings_data(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            print("📩 Received Data:", data)

            match_id = data.get("match_id")
            total_runs = data.get("total_runs")
            total_wickets = data.get("wickets")
            overs = data.get("overs")

            match = get_object_or_404(CricketMatch, id=match_id)

            # ✅ Get teams that have already batted
            previous_batting_teams = Innings.objects.filter(match=match).values_list("batting_team", flat=True)

            # ✅ Check if the same team is trying to bat again
            if match.batting_team.id in previous_batting_teams:
                return JsonResponse({
                    "status": "error",
                    "message": "This team has already batted! No more innings allowed."
                }, status=400)

            # ✅ Save the current innings data
            new_innings = Innings(
                match=match,
                batting_team=match.batting_team,
                bowling_team=match.bowling_team,
                total_runs=total_runs,
                total_wickets=total_wickets,
                overs=overs
            )
            new_innings.save()
            print("✅ Innings data saved.")

            # ✅ After 1 over, redirect user to setup page
            if overs >= 1:
                print("🔄 Over completed! Redirecting to setup page...")
                return JsonResponse({
                    "status": "success",
                    "message": "Over completed. Redirecting to setup.",
                    "redirect_url": "/strik/"
                })

            return JsonResponse({"status": "success", "message": "Data saved but innings not reset."})

        except Exception as e:
            print("❌ Error:", str(e))
            return JsonResponse({"status": "error", "message": str(e)}, status=500)

    return JsonResponse({"status": "error", "message": "Invalid request."}, status=400)
from django.http import JsonResponse
from .models import CricketMatch
def check_match_status(request):
    team_a_id = int(request.GET.get("team_a"))
    team_b_id = int(request.GET.get("team_b"))

    # Find any previous innings where the same team has already batted
    team_a_batted = CricketMatch.objects.filter(batting_team_id=team_a_id).exists()
    team_b_batted = CricketMatch.objects.filter(batting_team_id=team_b_id).exists()

    # ❌ Prevent any team from batting twice in the same match
    if team_a_batted and team_b_batted:
        return JsonResponse({
            "match_completed": True,
            "message": "❌ Match already completed! No more innings allowed."
        })

    if team_a_batted:
        return JsonResponse({
            "same_team_batting": True,
            "message": f"⚠️ Team {team_a_id} has already batted! Team {team_b_id} should bat now."
        })

    if team_b_batted:
        return JsonResponse({
            "same_team_batting": True,
            "message": f"⚠️ Team {team_b_id} has already batted! Team {team_a_id} should bat now."
        })

    return JsonResponse({"match_completed": False, "same_team_batting": False})
# views.py
from django.shortcuts import render
from .models import CricketMatch

from django.shortcuts import render
from .models import Innings

def innings_summary(request):
    innings_list = Innings.objects.select_related('match', 'batting_team', 'bowling_team').all()
    return render(request, 'scorecard.html', {'innings_list': innings_list})
