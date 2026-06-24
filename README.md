# \# Job-scraper-with-n8n

# 

# Automated job scraper that fetches, deduplicates, and scores job listings using JavaScript regex, then saves results to Google Sheets.

# 

# \## How it works

# 

# 1\. \*\*Schedule Trigger\*\* — runs the workflow automatically on a set schedule

# 2\. \*\*Query Loop\*\* — loops through multiple job titles and sends separate search requests to the JSearch API

# 3\. \*\*HTTP Request\*\* — fetches job listings in bulk from JSearch (via RapidAPI)

# 4\. \*\*Split Out\*\* — breaks the returned array into individual job items for processing

# 5\. \*\*Remove Duplicates\*\* — filters out any repeated job listings

# 6\. \*\*Classifier + Score Generator\*\* — uses a custom JavaScript regex engine to evaluate each job against your criteria and assigns a match score

# 7\. \*\*Format for Sheets\*\* — structures the data into a clean table format

# 8\. \*\*Save to Google Sheets\*\* — appends the scored results to a Google Sheet automatically

# 9\. \*\*Gmail Notification\*\* — sends a message when the workflow completes

# 

# \## Built with

# \- \[n8n](https://n8n.io) — workflow automation

# \- \[JSearch API](https://rapidapi.com/letscrape-6bfp2l5ba/api/jsearch) via RapidAPI — job data source

# \- Google Sheets — results storage

# \- Gmail — notifications

