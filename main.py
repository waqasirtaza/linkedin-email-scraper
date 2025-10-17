from config import LINKEDIN_EMAIL, LINKEDIN_PASSWORD, POST_URL
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from email_validator import validate_email, EmailNotValidError
import csv
import time

class LinkedInEmailScraper:
    def __init__(self):
        self.setup_driver()
        self.email_list = {}

    def setup_driver(self):
        chrome_options = Options()
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--window-size=1420,1080')
        # chrome_options.add_argument('--headless')  # Uncomment to run in headless mode
        
        service = Service('/opt/homebrew/bin/chromedriver')
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.wait = WebDriverWait(self.driver, 10)

    def login(self, user_email, user_password):
        try:
            self.driver.get('https://www.linkedin.com/login')
            
            # Wait for and fill email
            email_field = self.wait.until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            email_field.send_keys(user_email)
            
            # Fill password
            password_field = self.driver.find_element(By.ID, "password")
            password_field.send_keys(user_password)
            
            # Click submit
            submit_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            submit_button.click()
            
            # Wait for login to complete
            time.sleep(3)
            return True
            
        except Exception as e:
            print(f"Login failed: {str(e)}")
            return False

    def scrape_post(self, post_url):
        try:
            self.driver.get(post_url)
            time.sleep(3)  # Wait for page to load
            
            # Load more comments (adjust range as needed)
            for _ in range(3):
                try:
                    load_more = self.driver.find_element(
                        By.CSS_SELECTOR, 
                        ".comments-comments-list__show-previous-container button"
                    )
                    load_more.click()
                    time.sleep(2)
                except:
                    break

            # Get all comments
            comments = self.driver.find_elements(
                By.CSS_SELECTOR, 
                ".comments-post-meta__name-text"
            )
            
            # Extract emails from comments
            for comment in comments:
                try:
                    name = comment.text
                    comment_text = comment.find_element(
                        By.XPATH, 
                        "./following-sibling::span"
                    ).text
                    
                    # Extract email using regex or string operations
                    # This is a simple example - you might want to improve email detection
                    words = comment_text.split()
                    for word in words:
                        if '@' in word and '.' in word:
                            try:
                                valid_email = validate_email(word)
                                self.email_list[name] = valid_email.email
                            except EmailNotValidError:
                                continue
                                
                except Exception as e:
                    continue

        except Exception as e:
            print(f"Error scraping post: {str(e)}")

    def save_to_csv(self, filename='emails.csv'):
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Name', 'Email'])
            for name, email in self.email_list.items():
                writer.writerow([name, email])

    def close(self):
        self.driver.quit()

def main():
    # Initialize scraper
    scraper = LinkedInEmailScraper()
    user_email = LINKEDIN_EMAIL
    user_password = LINKEDIN_PASSWORD
    post_url = POST_URL
    
    
    try:
        # Login
        if scraper.login(user_email, user_password):
            print("Successfully logged in")
            
            # Scrape post
            scraper.scrape_post(post_url)
            
            # Save results
            scraper.save_to_csv()
            print("Emails saved to emails.csv")
            
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        
    finally:
        scraper.close()

if __name__ == "__main__":
    main()

