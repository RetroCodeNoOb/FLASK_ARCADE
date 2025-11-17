from flask import Flask, render_template, request, redirect, url_for, session
import requests
import json
import random
app = Flask(__name__)
app.secret_key = 'a_very_secure_secret_key_for_sessions_12345'
ROWS = 6
COLS = 7
EMPTY = '.'
WEATHER_ICON_MAP = {
    'Clear': '☀️',
    'Cloudy': '☁️',
    'Rain': '☔',
    'Thunderstorm': '⛈️',
    'Snow': '❄️',
    'Mist': '🌫️',
    'Haze': '🌫️',
    'Drizzle': '🌦️',
    'Overcast': '☁️',
    'default': '🌡️'
}
def get_current_weather():
    api_key = "8a0aa343fe29dc8ca362cb8924a27e04" 
    city = "Noida,IN"
    base_url = "http://api.openweathermap.org/data/2.5/weather?q=Noida,IN&APPID=8a0aa343fe29dc8ca362cb8924a27e04"
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric'  # Use 'imperial' for Fahrenheit
    }
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status() # Raises error for 4xx/5xx codes
        data = response.json()
        # OpenWeatherMap structure parsing
        city_name = data.get('name', city)
        temp_val = data['main']['temp']
        temp_celsius = f"{int(temp_val)}°C" # Rounding to integer for cleaner look
        # 'weather' is a list, we take the first item
        condition_main = data['weather'][0]['main'] # e.g., "Rain", "Clouds", "Clear"       
        # Map the condition to an emoji
        icon = WEATHER_ICON_MAP.get(condition_main, WEATHER_ICON_MAP['default'])
        return {
            'location': city_name,
            'temp': temp_celsius,
            'condition': condition_main,
            'icon': icon
        }
    except Exception as e:
        print(f"Error fetching weather: {e}")
        # Fallback data so the app doesn't crash
        return {
            'location': "(Offline)",
            'temp': "--",
            'condition': "No Data",
            'icon': '❌'
        }   
def _init_connect4():
    """Initializes a new, empty Connect Four board state."""
    board = [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]
    return {
        'board': board,
        'current_player': 'X',
        'game_over': False,
        'message': "Player X's turn."
    } 
def check_win(board, piece):
    """
    Checks the entire board for 4-in-a-row for the given piece (X or O)
    in all four directions: horizontal, vertical, and two diagonals.
    """
    for r in range(ROWS):
        for c in range(COLS - 3):
            if (board[r][c] == piece and board[r][c+1] == piece and 
                board[r][c+2] == piece and board[r][c+3] == piece):
                return True
    for c in range(COLS):
        for r in range(ROWS - 3):
            if (board[r][c] == piece and board[r+1][c] == piece and 
                board[r+2][c] == piece and board[r+3][c] == piece):
                return True
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if (board[r][c] == piece and board[r+1][c+1] == piece and 
                board[r+2][c+2] == piece and board[r+3][c+3] == piece):
                return True
    for r in range(3, ROWS): 
        for c in range(COLS - 3):
            if (board[r][c] == piece and board[r-1][c+1] == piece and 
                board[r-2][c+2] == piece and board[r-3][c+3] == piece):
                return True
    return False
@app.route('/')
def index():
    """Renders the main arcade lobby page with weather data."""
    # Fetch weather data for the lobby page
    weather_data = get_current_weather()
    return render_template('lobby.html', weather_data=weather_data)
@app.route('/rps')
def rps_game():
    """Initializes and renders the RPS game page (index.html)."""
    if 'rps_score' not in session:
        session['rps_score'] = {
            'player': 0,
            'computer': 0,
            'result': "Ready to play Rock, Paper, Scissors! Make your choice below."
        }
    return render_template('index.html', game_data=session['rps_score']) 
@app.route('/play', methods=['POST'])
def play():
    """Handles the RPS game logic (move and score update)."""
    user_choice = request.form.get('choice') 
    choices = ['Rock', 'Paper', 'Scissors']
    computer_choice = random.choice(choices)
    result_message = ""
    if user_choice == computer_choice:
        result_message = "It's a Tie!"
    elif (user_choice == 'Rock' and computer_choice == 'Scissors') or \
         (user_choice == 'Paper' and computer_choice == 'Rock') or \
         (user_choice == 'Scissors' and computer_choice == 'Paper'):
        result_message = f"You chose {user_choice}. Computer chose {computer_choice}. You Win!"
        session['rps_score']['player'] += 1
    else:
        result_message = f"You chose {user_choice}. Computer chose {computer_choice}. Computer Wins!"
        session['rps_score']['computer'] += 1
    session['rps_score']['result'] = result_message
    session.modified = True
    return redirect(url_for('rps_game'))
@app.route('/reset')
def reset():
    session.pop('rps_score', None)
    return redirect(url_for('rps_game'))
@app.route('/connect4')
def connect4_game():
    """Initializes and renders the Connect Four game page."""
    if 'connect4' not in session:
        session['connect4'] = _init_connect4()
    return render_template('connect4.html', game_data=session['connect4'])
@app.route('/connect4_reset')
def connect4_reset():
    session.pop('connect4', None)
    return redirect(url_for('connect4_game')) 
@app.route('/connect4_move', methods=['POST'])
def connect4_move():
    """Handles a player's move, gravity, win check, and turn switch."""
    game_state = session.get('connect4')
    if not game_state or game_state['game_over']:
        return redirect(url_for('connect4_game'))
    try:
        col_index = int(request.form.get('column'))
    except (TypeError, ValueError):
        game_state['message'] = "Invalid move."
        session.modified = True
        return redirect(url_for('connect4_game'))
    board = game_state['board']
    current_player = game_state['current_player']
    placed = False
    for row in range(ROWS - 1, -1, -1): 
        if board[row][col_index] == EMPTY:
            board[row][col_index] = current_player
            placed = True
            break 
    if not placed:
        game_state['message'] = "Column is full! Choose another."
        session.modified = True
        return redirect(url_for('connect4_game'))
    if check_win(board, current_player):
        game_state['game_over'] = True
        game_state['message'] = f"PLAYER {current_player} WINS! 🎉"
    elif all(game_state['board'][0][c] != EMPTY for c in range(COLS)):
        game_state['game_over'] = True
        game_state['message'] = "Game is a Tie!"
    if not game_state['game_over']:
        next_player = 'O' if current_player == 'X' else 'X'
        game_state['current_player'] = next_player
        game_state['message'] = f"Player {next_player}'s turn."
    session.modified = True 
    return redirect(url_for('connect4_game'))
if __name__ == '__main__':
    app.run(debug=True)