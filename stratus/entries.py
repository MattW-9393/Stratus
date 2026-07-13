from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from datetime import date, datetime
from .models import db, Entry

entries = Blueprint('entries', __name__)

@entries.route('/')
@login_required
def dashboard():
    user_entries = Entry.query.filter_by(
        user_id=current_user.id
    ).order_by(Entry.entry_date.desc()).all()

    today_entry = Entry.query.filter_by(
        user_id=current_user.id,
        entry_date=date.today()
    ).first()

    return render_template('dashboard.html',
                           entries=user_entries,
                           today_entry=today_entry)


@entries.route('/entry/new', methods=['GET', 'POST'])
@login_required
def new_entry():
    if request.method == 'POST':
        entry_date_str = request.form.get('entry_date')
        entry_date = datetime.strptime(entry_date_str, '%Y-%m-%d').date()

        # Check for duplicate entry on this date
        existing = Entry.query.filter_by(
            user_id=current_user.id,
            entry_date=entry_date
        ).first()

        if existing:
            flash(f'You already have an entry for {entry_date}.')
            return redirect(url_for('entries.new_entry'))

        mood = int(request.form.get('mood'))
        stress = int(request.form.get('stress'))
        well_rested = int(request.form.get('well_rested'))

        # Validate scores are within range
        if not all(1 <= score <= 7 for score in [mood, stress, well_rested]):
            flash('All scores must be between 1 and 7.')
            return redirect(url_for('entries.new_entry'))

        entry = Entry(
            user_id=current_user.id,
            entry_date=entry_date,
            mood=mood,
            stress=stress,
            well_rested=well_rested
        )

        db.session.add(entry)
        db.session.commit()

        return redirect(url_for('entries.dashboard'))

    # Default date to today for the form
    return render_template('new_entry.html', today=date.today().isoformat())


@entries.route('/entry/<int:entry_id>')
@login_required
def view_entry(entry_id):
    entry = Entry.query.filter_by(
        id=entry_id,
        user_id=current_user.id
    ).first_or_404()

    return render_template('view_entry.html', entry=entry)