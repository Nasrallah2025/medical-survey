from flask import Blueprint, request, jsonify
from src.models.survey_response import SurveyResponse
from src.database.db import db
from datetime import datetime

survey_bp = Blueprint('survey', __name__)

@survey_bp.route('/api/survey/submit', methods=['POST'])
def submit_survey():
    """Submit survey response"""
    try:
        data = request.get_json()
        
        # Create new survey response
        response = SurveyResponse(
            fullName=data.get('fullName'),
            phoneNumber=data.get('phoneNumber'),
            emailAddress=data.get('emailAddress'),
            city=data.get('city'),
            hospital=data.get('hospital'),
            q1_specialty=data.get('q1'),
            q1_other=data.get('q1_other'),
            q2a_work_setting=data.get('q2a'),
            q2b_region=data.get('q2b'),
            q2b_other=data.get('q2b_other'),
            q3_cases_per_week=data.get('q3'),
            q4_common_conditions=str(data.get('q4', [])),
            q4_other=data.get('q4_other'),
            q5_challenges=str(data.get('q5', [])),
            q6_need_new_options=data.get('q6'),
            q7_prefer_topical=data.get('q7'),
            q8_advantages=str(data.get('q8', [])),
            q9_preferred_cases=str(data.get('q9', [])),
            q10_appropriate_price=data.get('q10'),
            q11_important_characteristic=data.get('q11'),
            q11_other=data.get('q11_other'),
            submitted_at=datetime.utcnow()
        )
        
        db.session.add(response)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Survey response submitted successfully',
            'response_id': response.id
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Error submitting survey: {str(e)}'
        }), 500

@survey_bp.route('/api/survey/responses', methods=['GET'])
def get_responses():
    """Get all survey responses"""
    try:
        responses = SurveyResponse.query.order_by(SurveyResponse.submitted_at.desc()).all()
        
        return jsonify({
            'success': True,
            'count': len(responses),
            'responses': [response.to_dict() for response in responses]
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error fetching responses: {str(e)}'
        }), 500

@survey_bp.route('/api/survey/export', methods=['GET'])
def export_responses():
    """Export survey responses as CSV"""
    try:
        import csv
        from io import StringIO
        
        responses = SurveyResponse.query.order_by(SurveyResponse.submitted_at.desc()).all()
        
        # Create CSV
        output = StringIO()
        writer = csv.writer(output)
        
        # Write header
        writer.writerow([
            'ID', 'Full Name', 'Phone', 'Email', 'City', 'Hospital',
            'Specialty', 'Work Setting', 'Region', 'Cases/Week',
            'Common Conditions', 'Challenges', 'Need New Options',
            'Prefer Topical', 'Advantages', 'Preferred Cases',
            'Appropriate Price', 'Important Characteristic', 'Submitted At'
        ])
        
        # Write data
        for r in responses:
            writer.writerow([
                r.id,
                r.fullName,
                r.phoneNumber or '',
                r.emailAddress or '',
                r.city,
                r.hospital,
                r.q1_specialty + (f' ({r.q1_other})' if r.q1_other else ''),
                r.q2a_work_setting,
                r.q2b_region + (f' ({r.q2b_other})' if r.q2b_other else ''),
                r.q3_cases_per_week,
                r.q4_common_conditions,
                r.q5_challenges,
                r.q6_need_new_options,
                r.q7_prefer_topical,
                r.q8_advantages,
                r.q9_preferred_cases,
                r.q10_appropriate_price,
                r.q11_important_characteristic + (f' ({r.q11_other})' if r.q11_other else ''),
                r.submitted_at.strftime('%Y-%m-%d %H:%M:%S')
            ])
        
        output.seek(0)
        
        from flask import Response
        return Response(
            output.getvalue(),
            mimetype='text/csv',
            headers={'Content-Disposition': 'attachment; filename=survey_responses.csv'}
        )
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error exporting responses: {str(e)}'
        }), 500

