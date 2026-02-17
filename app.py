from flask import Flask, render_template, request, session, jsonify
import random
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return 'tie'
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'paper' and computer_choice == 'rock') or \
         (user_choice == 'scissors' and computer_choice == 'paper'):
        return 'user'
    else:
        return 'ai'

@app.route('/')
def index():
    if 'player_score' not in session:
        session['player_score'] = 0
    if 'ai_score' not in session:
        session['ai_score'] = 0
    return render_template('index.html', player_score=session['player_score'], ai_score=session['ai_score'])

@app.route('/play', methods=['POST'])
def play():
    data = request.json
    user_choice = data.get('choice')
    computer_choice = get_computer_choice()
    
    result_code = determine_winner(user_choice, computer_choice)
    
    if result_code == 'user':
        session['player_score'] += 1
        result_message = "You Won!"
    elif result_code == 'ai':
        session['ai_score'] += 1
        result_message = "AI Won!"
    else:
        result_message = "It's a Tie!"
        
    game_over = False
    match_winner = None
    
    if session['player_score'] >= 3:
        game_over = True
        match_winner = "Player"
    elif session['ai_score'] >= 3:
        game_over = True
        match_winner = "AI"
        
    return jsonify({
        'user_choice': user_choice,
        'computer_choice': computer_choice,
        'result': result_message,
        'player_score': session['player_score'],
        'ai_score': session['ai_score'],
        'game_over': game_over,
        'match_winner': match_winner,
        'result_code': result_code
    })

@app.route('/reset', methods=['POST'])
def reset():
    session['player_score'] = 0
    session['ai_score'] = 0
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True)
