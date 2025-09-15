import os
from flask import Blueprint, render_template, request, redirect, url_for, session, flash, send_from_directory, current_app
from datetime import date

portofolio_bp = Blueprint('portofolio', __name__, url_prefix='/')

@portofolio_bp.route('/')
def portofolio():
    return render_template('/WebPortofolio/portofolio.html')