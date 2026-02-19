from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)
DATA_FILE = 'events.json'

def load_events():
    """Load events from JSON file"""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except:
        return []

def save_events(events):
    """Save events to JSON file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(events, f, indent=4)

@app.route('/')
def index():
    """Home page - list all events"""
    search_query = request.args.get('search', '').lower()
    events = load_events()
    
    if search_query:
        events = [e for e in events if search_query in e['title'].lower() or search_query in e['description'].lower()]
    
    return render_template('index.html', events=events, search_query=search_query)

@app.route('/add', methods=['GET', 'POST'])
def add_event():
    """Add new event"""
    if request.method == 'POST':
        events = load_events()
        new_event = {
            'id': len(events) + 1,
            'title': request.form['title'],
            'description': request.form['description'],
            'date': request.form['date'],
            'time': request.form['time'],
            'location': request.form['location'],
            'category': request.form['category']
        }
        events.append(new_event)
        save_events(events)
        return redirect(url_for('index'))
    return render_template('add_event.html')

@app.route('/event/<int:event_id>')
def event_detail(event_id):
    """View event details"""
    events = load_events()
    event = next((e for e in events if e['id'] == event_id), None)
    if event:
        return render_template('event_detail.html', event=event)
    return redirect(url_for('index'))

@app.route('/delete/<int:event_id>')
def delete_event(event_id):
    """Delete an event"""
    events = load_events()
    events = [e for e in events if e['id'] != event_id]
    save_events(events)
    return redirect(url_for('index'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        # For demo purposes, just redirect to home
        # In production, would validate credentials
        return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        # For demo purposes, just redirect to home
        # In production, would create user account
        return redirect(url_for('index'))
    return render_template('register.html')

if __name__ == '__main__':
    app.run()
