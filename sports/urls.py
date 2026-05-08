from django.urls import path
from . import views
urlpatterns = [
    path('competition/', views.competition, name='competition'),
    path('loginpage/', views.loginpage, name='loginpage'),
    path('eventregister/', views.eventregister, name='eventregister'),
    path("fetch-participants/", views.fetch_participants, name="fetch_participants"),    
    path('submit-race-results/',views. submit_race_results, name='submit_race_results'),
    path('result/', views.result, name='result'),
    path("login-view/", views.login_view, name="login_view"),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('team/', views.team, name='team'),
    path("get-player-name/", views.getplayername, name="get-player-name"),
    path('register-team/', views.register_team, name='register_team'),
    path('register-player/', views.register_player, name='register_player'),
    path("get-participant-name/", views.get_participant_name, name="get_participant_name"),
    path("stats/", views.stats, name="stats"),
    path('match-input/', views.match_input, name='match_input'),  # ✅ Ensure this exists
    path('match_list/', views.match_list, name='match_list'),  # Optional for listing matches
    path("manager/", views.manager, name="manager"), 
    path('register-cricket-team/', views.register_cricket_team, name='register_cricket_team'),
    path('register-cricket-player/', views.register_cricket_player, name='register_cricket_player'),
    path('strik/', views.strik, name='strik'),
    path('get-teams/', views.get_teams, name='get_teams'),
    path('get-cricket-players/', views.get_cricket_players,name='get-cricket-player'),
    path('match-setup/', views.match_setup, name='match_setup'),  # Ensure this is correct
    path('score/', views.scoring, name='score'),  # Score page after match setup
    path("scoring/<int:match_id>/", views.score_page, name="scoring_page"),  # ✅ Correct Scoring URL
    path("update-batsman/<int:match_id>/", views.update_batsman, name="update_batsman"),
    path("scoring/<int:match_id>/", views.score_page, name="score_page"),
    path('index/', views.index, name='index'),
    path('match_list/', views.match_list, name='match_list'),
    path('match/<int:match_id>/', views.match_detail, name='match_detail'),
    path('update-bowler/<int:match_id>/', views.update_bowler, name='update_bowler'),
    path('results/', views.results, name='results'),
    path('admin_view/', views.admin, name='admin'),
    path('save_innings_data/', views.save_innings_data, name='save_innings_data'),
    path("check-match-status/", views.check_match_status, name="check_match_status"), 
    path("scorecard/", views.innings_summary, name="innings_summary"),
]






























