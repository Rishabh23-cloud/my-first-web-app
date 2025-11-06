# USED TO ROOTING/CREATING VIEWS
# views.py: Contains route functions mapping URLs to responses (HTML/JSON) for better organization


from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from .models import Note
from . import db
from datetime import datetime

myviews=Blueprint('url_views',__name__)

@myviews.route('/',methods=['GET','POST'])
@login_required #cant access home untill user not login 
def home():
    if request.method == 'POST':
        # First, get the note from the form
        note_text = request.form.get('note')  # <-- make sure this line is ABOVE usage

        if len(note_text) < 1:
            flash('Note is too short!', category='error')
        else:
            # Use the correct 'note_text' variable here
            new_note = Note(data=note_text, user_id=current_user.id)
            db.session.add(new_note)
            db.session.commit()
            # flash('Note added!', category='success')

        # Redirect after POST to prevent resubmission
        return redirect(url_for('url_views.home'))

    # Prepare notes with relative time
    notes_with_time = []
    now = datetime.utcnow()
    for note in current_user.notes:
        delta = now - note.date
        seconds = int(delta.total_seconds())
        if seconds < 60:
            time_text = "just now" if seconds < 5 else f"{seconds} seconds ago"
        elif seconds < 3600:
            minutes = seconds // 60
            time_text = f"{minutes} minute{'s' if minutes > 1 else ''} ago"
        elif seconds < 86400:
            hours = seconds // 3600
            time_text = f"{hours} hour{'s' if hours > 1 else ''} ago"
        else:
            time_text = note.date.strftime('%b %d, %Y')

        notes_with_time.append({'note': note, 'time_text': time_text})

    return render_template('home.html', user=current_user, notes=notes_with_time)

@myviews.route('/close_note/<int:note_id>', methods=['POST'])
@login_required
def close_note(note_id):
    note_to_delete = Note.query.get_or_404(note_id)
    if note_to_delete.user_id == current_user.id:
        db.session.delete(note_to_delete)
        db.session.commit()
        # flash('Note closed/deleted!', category='success')
    else:
        flash('You cannot delete this note.', category='error')
    return redirect(url_for('url_views.home'))
