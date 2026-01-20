from flask_wtf import FlaskForm
from flask_wtf.file import FileRequired, FileAllowed
from wtforms import StringField, PasswordField,IntegerField,FloatField
from wtforms.fields.simple import SubmitField, FileField
from wtforms.validators import DataRequired, length, equal_to


class registerform(FlaskForm):
    password= PasswordField("პაროლი", validators=[DataRequired(), length(min=8)])
    repeat_password = PasswordField("გაიმეორე პაროლი", validators=[DataRequired(), equal_to("password")])
    username= StringField("მომხმარებლის სახელი", validators=[DataRequired(), length(min=1,max=20)])
    submit=SubmitField("რეგისტრაცია")

class loginform(FlaskForm):
    username = StringField("მომხმარებლის სახელი", validators=[DataRequired()])
    password=PasswordField("პაროლი",validators=[DataRequired()])
    login=SubmitField("შესვლა")

class productform(FlaskForm):
    img=StringField("ფოტო", validators=[DataRequired()])
    price=IntegerField("ფასი")
    name = StringField("პროდუქტის სახელი")
    category=IntegerField("კატეგორია")
    submit=SubmitField("შექმნა")