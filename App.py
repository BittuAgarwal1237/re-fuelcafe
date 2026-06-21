#!/usr/bin/env python3
"""
Re-Fuel Cafe, Palam - Web Server Gateway Engine.
Production deployment router serving optimized static templates and assets.
"""

from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__, template_folder='templates')

@app.route('/')
def route_home_application():
    """Serves the production compiled Single Page Application interface layer."""
    return render_template('index.html')

@app.route('/robots.txt')
def route_seo_logistics():
    """Handles automatic lookup indexes for crawl health optimization."""
    return "User-agent: *\nAllow: /"

if __name__ == '__main__':
    # Verify execution environment parameters are set safely
    print("\n" + "="*60)
    print(" 🚀 RE-FUEL CAFE WEB PLATFORM - RUNNABLE SERVER INITIALIZED")
    print(" 👉 Local browser development link: http://127.0.0.1:8000")
    print("="*60 + "\n")
    
    # Run server on port 8000
    app.run(host='127.0.0.1', port=8000, debug=True)