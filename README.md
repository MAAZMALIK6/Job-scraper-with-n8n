# Job-board lead scraper (n8n + JSearch)

A scheduled n8n workflow that pulls fresh job listings for several job titles, removes duplicates, scores each listing with a custom JavaScript regex classifier, and appends the matches to Google Sheets with a Gmail summary when the run finishes.

Companies that are actively hiring are warm leads for staffing, recruitment and B2B service businesses. At Mavericks United this workflow surfaced **200+ potential-client leads a day** for the business development team.

![Workflow](https://maazmalik6.github.io/assets/work-jobscraper.png)

## How it works

```mermaid
flowchart LR
    A[Schedule trigger] --> B[Loop over job titles]
    B --> C[JSearch API via RapidAPI]
    C --> D[Split into single listings]
    D --> E[Remove duplicates]
    E --> F[Regex classifier + score]
    F --> G[Format rows]
    G --> H[Append to Google Sheets]
    H --> I[Gmail summary]
```

1. **Schedule trigger** runs the workflow automatically.
2. **Query loop** sends a separate JSearch request for each job title.
3. **HTTP Request** fetches listings in bulk from JSearch (RapidAPI).
4. **Split Out** turns the response into one item per listing.
5. **Remove Duplicates** drops listings already seen in the run.
6. **Classifier + score generator** is a custom JavaScript regex engine that checks each listing against your criteria (title, remote, seniority, keywords) and assigns a match score.
7. **Format for Sheets** shapes the data into clean columns.
8. **Save to Google Sheets** appends the scored rows.
9. **Gmail** sends a message when the run completes.

## Setup

1. Import `Job-scraper.json` into n8n (Workflows → Import from file).
2. Get a JSearch key on [RapidAPI](https://rapidapi.com/letscrape-6bfp2l5ba/api/jsearch) and put it in the `X-RapidAPI-Key` header of the **HTTP Request** node, or better, store it as an n8n header-auth credential.
3. Connect your Google Sheets and Gmail credentials, then replace `YOUR_GOOGLE_SHEET_ID` and `you@example.com`.
4. Edit the job titles in **Query loop** and the scoring rules in **Classifier + score generator**.
5. Activate the workflow and set the schedule you want.

## Built with
- [n8n](https://n8n.io): workflow automation
- [JSearch API](https://rapidapi.com/letscrape-6bfp2l5ba/api/jsearch) via RapidAPI: job data
- Google Sheets: results storage
- Gmail: run notifications

## License
MIT
