# The Opportunity Tracker v3.0 - by Amin Rahimi
# This smart bot finds and filters entry-level job opportunities from a given source.

from bs4 import BeautifulSoup

# --- Simulated Battlefield (Mock Data) ---
# The entire webpage is stored in a text variable for reliability.
html_content = """
<html>
<body>
    <h1>Job Listings</h1>
    <h2>Data Analyst with SQL</h2>
    <h2>Frontend Developer (React)</h2>
    <h2>Senior Python Developer</h2>
    <h2>Entry-level Python Scraper Needed</h2>
    <h2>UX/UI Designer</h2>
    <h2>Junior Python Programmer</h2>
</body>
</html>
"""
# --- End of Simulator ---

# We feed our own simulated text to the parser instead of relying on the internet
soup = BeautifulSoup(html_content, 'html.parser')

# The logic remains flawless
job_listings = soup.find_all('h2')

print("--- [Full Scan] All opportunities detected (before filtering): ---")
for job in job_listings:
    print(f"* {job.text}")
print("-" * 30)

print("\n--- [Final Report] Python-related opportunities found: ---")
for job in job_listings:
    job_title = job.text
    if "Python" in job_title:
        print(f"- {job_title}")
print("-" * 30)
