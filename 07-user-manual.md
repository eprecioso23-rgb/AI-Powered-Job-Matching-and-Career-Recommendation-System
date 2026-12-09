# 7. User Manual

## 7.1 Opening the Dashboard

- **Online:** open the link provided by your administrator.
- **On your computer:** follow the Quick Start in the [README](../README.md), then open `http://localhost:8501`.

Use the **Navigation** menu on the left to move between pages.

## 7.2 For Graduating Students

### Step 1: Create your profile

1. Select **My Profile**.
2. Enter your **course**.
3. Type your **skills**, separated by commas (for example: `python, excel, communication`).
4. Choose a **preferred location** and **preferred category**.
5. Check that the completeness bar reaches 100%.

### Step 2: Find jobs

1. Select **Find Jobs**.
2. Use the **Minimum match score** slider in the sidebar.
3. Optionally choose one or more categories.
4. Read the table. Jobs with higher scores are better matches for your profile.

### Step 3: Check your skills gap

1. Select **Skills Gap**.
2. Choose a job.
3. Read **Skills you have** and **Skills to strengthen**. Use the second list to plan what to learn next.

### Step 4: Download a report

1. Select **Reports**.
2. Review the table, then click **Download matches (CSV)**.

## 7.3 For Career Office Personnel

Select **Dashboard** to see how many vacancies are loaded, which skills appear most often in vacancies, and which categories have the most openings. Use these results in career guidance and in discussions about matching the curriculum to the job market.

## 7.4 For the Administrator

1. Prepare a CSV that follows the [Data Dictionary](04-data-dictionary.md).
2. Save it to `data/processed/jobs.csv` (or replace the sample file).
3. Restart the app and confirm that **Vacancies loaded** shows the expected number.

## 7.5 Tips

- Use common skill names (for example "excel", not "I can use Microsoft Excel well").
- The match score is a guide. A lower score does not mean you cannot apply, and a higher score does not promise a job.
- Your profile is kept only during your session and is not saved.

## 7.6 Troubleshooting

| Problem | What to do |
|---|---|
| All scores are 0 | Complete your profile, especially skills |
| No jobs shown | Lower the minimum match score |
| Page looks out of date | Refresh the browser |
| App will not start | See [Deployment and Maintenance](08-deployment-and-maintenance.md) |
