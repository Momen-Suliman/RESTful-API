'''
CS 3700 - Networking & Distributed Computing - Fall 2025
Instructor: Thyago Mota
Student(s):
Description: Project 02 - Incidents WS (routes)
'''

from api import app, db
from api.models import Incident, Key
from flask import request, jsonify

# TODO #3: complete the view function that returns a json with all of the incidents that satisfy the search criteria
@app.get('/incidents')
def get_incidents():
    """
    Returns a list of incidents that satisfy a search criteria
    """
    #check provided key against db
    api_key = request.args.get('key', default=None, type=str)
    key = db.session.query(Key).filter_by(key=api_key).first()
    if not key:
        return jsonify({'error': 'Unauthorized'}), 401
    query = db.session.query(Incident)
    #get search parameters and offset, query.offset(offset_value) defaults to 0

    event_date = request.args.get('event_date', default=None, type=str)
    year = request.args.get('year', default=None, type=int)
    month = request.args.get('month', default=None, type=int)
    actor = request.args.get('actor', default=None, type=str)
    actor_type = request.args.get('actor_type', default=None, type=str)
    actor_country = request.args.get('actor_country', default=None, type=str)
    organization = request.args.get('organization', default=None, type=str)
    industry_code = request.args.get('industry_code', default=None, type=int)
    industry = request.args.get('industry', default=None, type=str)
    motive = request.args.get('motive', default=None, type=str)
    event_type = request.args.get('event_type', default=None, type=str)
    event_subtype = request.args.get('event_subtype', default=None, type=str)
    country = request.args.get('country', default=None, type=str)

    offset_value = request.args.get('offset', default=0, type=int)
    #apply filters based on provided parameters
    if event_date:
        query = query.filter_by(event_date=event_date)
    if year:
        query = query.filter_by(year=year)
    if month:
        query = query.filter_by(month=month)
    if actor:
        query = query.filter_by(actor=actor)
    if actor_type:
        query = query.filter_by(actor_type=actor_type)
    if actor_country:
        query = query.filter_by(actor_country=actor_country)
    if organization:
        query = query.filter_by(organization=organization)
    if industry_code:
        query = query.filter_by(industry_code=industry_code)
    if industry:
        query = query.filter_by(industry=industry)
    if motive:
        query = query.filter_by(motive=motive)
    if event_type:
        query = query.filter_by(event_type=event_type)
    if event_subtype:
        query = query.filter_by(event_subtype=event_subtype)
    if country:
        query = query.filter_by(country=country)
    #apply offset
    query = query.offset(offset_value)
    incidents = [incident.as_dict() for incident in query.all()]
    if not incidents:
        return jsonify({'error': 'No incidents found'}), 404
    #get results and convert to list of dicts
    return jsonify(incidents), 200
