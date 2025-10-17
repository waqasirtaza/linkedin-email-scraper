# LinkedIn Email Scraper

A Python script that scrapes email addresses from comments on LinkedIn posts using Selenium WebDriver.

## Prerequisites

- Python 3.x
- Chrome Browser
- ChromeDriver

## Installation

1. Clone the repository
```bash
git clone https://github.com/yourusername/linkedin-email-scraper.git
cd linkedin-email-scraper

    

    
Create and activate virtual environment
    
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

    

    
Install required packages
    
pip install -r requirements.txt

    

    
Install ChromeDriver
    
brew install --cask chromedriver  # On Mac

    

    
For other operating systems, download from: https://chromedriver.chromium.org/downloads

Configuration
Create a config.py file with your LinkedIn credentials:

    
LINKEDIN_EMAIL = "your_email@example.com"
LINKEDIN_PASSWORD = "your_password"
POST_URL = "your_linkedin_post_url"

    

    
⚠️ Note: Never commit your config.py file with real credentials to GitHub!

Usage
Update config.py with your credentials
Run the script:
    
python main.py

    

    
The script will:

Login to LinkedIn
Navigate to specified post
Scrape email addresses from comments
Save results to emails.csv
Output
Results are saved in emails.csv with format:

    
name,email
John Doe,john@example.com

    

    
Security Note
Add config.py to your .gitignore file
Never share or commit your LinkedIn credentials
Use the script responsibly and in accordance with LinkedIn's terms of service

