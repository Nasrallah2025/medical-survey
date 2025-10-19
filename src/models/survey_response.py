from src.database.db import db
from datetime import datetime

class SurveyResponse(db.Model):
    """Survey Response Model"""
    __tablename__ = 'survey_responses'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Registration Information
    fullName = db.Column(db.String(200), nullable=False)
    phoneNumber = db.Column(db.String(50))
    emailAddress = db.Column(db.String(200))
    city = db.Column(db.String(100), nullable=False)
    hospital = db.Column(db.String(300), nullable=False)
    
    # Question 1
    q1_specialty = db.Column(db.String(200), nullable=False)
    q1_other = db.Column(db.String(200))
    
    # Question 2
    q2a_work_setting = db.Column(db.String(100), nullable=False)
    q2b_region = db.Column(db.String(100), nullable=False)
    q2b_other = db.Column(db.String(200))
    
    # Question 3
    q3_cases_per_week = db.Column(db.String(50), nullable=False)
    
    # Question 4
    q4_common_conditions = db.Column(db.Text)
    q4_other = db.Column(db.String(200))
    
    # Question 5
    q5_challenges = db.Column(db.Text)
    
    # Question 6
    q6_need_new_options = db.Column(db.String(100), nullable=False)
    
    # Question 7
    q7_prefer_topical = db.Column(db.String(100), nullable=False)
    
    # Question 8
    q8_advantages = db.Column(db.Text)
    
    # Question 9
    q9_preferred_cases = db.Column(db.Text)
    
    # Question 10
    q10_appropriate_price = db.Column(db.String(50), nullable=False)
    
    # Question 11
    q11_important_characteristic = db.Column(db.String(200), nullable=False)
    q11_other = db.Column(db.String(200))
    
    # Metadata
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'fullName': self.fullName,
            'phoneNumber': self.phoneNumber,
            'emailAddress': self.emailAddress,
            'city': self.city,
            'hospital': self.hospital,
            'q1_specialty': self.q1_specialty,
            'q1_other': self.q1_other,
            'q2a_work_setting': self.q2a_work_setting,
            'q2b_region': self.q2b_region,
            'q2b_other': self.q2b_other,
            'q3_cases_per_week': self.q3_cases_per_week,
            'q4_common_conditions': self.q4_common_conditions,
            'q4_other': self.q4_other,
            'q5_challenges': self.q5_challenges,
            'q6_need_new_options': self.q6_need_new_options,
            'q7_prefer_topical': self.q7_prefer_topical,
            'q8_advantages': self.q8_advantages,
            'q9_preferred_cases': self.q9_preferred_cases,
            'q10_appropriate_price': self.q10_appropriate_price,
            'q11_important_characteristic': self.q11_important_characteristic,
            'q11_other': self.q11_other,
            'submitted_at': self.submitted_at.isoformat()
        }
    
    def __repr__(self):
        return f'<SurveyResponse {self.id} - {self.q1_specialty}>'

