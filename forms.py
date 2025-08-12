from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Optional

class FeedbackForm(FlaskForm):
    name = StringField("Name", validators=[Optional()])
    email = StringField("Email", validators=[Optional(), Email()])
    message = TextAreaField("Message", validators=[
        DataRequired(message="Message is required."),
        Length(min=10, message="Message must be at least 10 characters.")
    ])
    submit = SubmitField("Send Feedback")
