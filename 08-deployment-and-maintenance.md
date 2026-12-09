# 8. Deployment and Maintenance

## 8.1 Requirements

- Python 3.10 or later
- Packages listed in `requirements.txt`
- A modern web browser

## 8.2 Run Locally

```bash
python -m venv venv
venv\Scripts\activate            # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
streamlit run app.py
```

## 8.3 Upload to GitHub

1. Create a new repository on GitHub (for example `ai-job-matching-dashboard`).
2. Click **Add file → Upload files**, drag in the project files and folders, and click **Commit changes**.
3. Or, with Git installed:

```bash
git init
git add .
git commit -m "Initial commit: job matching dashboard"
git branch -M main
git remote add origin https://github.com/[username]/ai-job-matching-dashboard.git
git push -u origin main
```

## 8.4 Deploy Online (Streamlit Community Cloud)

GitHub Pages only hosts static sites, so it cannot run a Streamlit app.

1. Make sure `app.py` and `requirements.txt` are in the repository root.
2. Sign in to Streamlit Community Cloud with your GitHub account.
3. Choose **New app**, select the repository and branch, and set the main file to `app.py`.
4. Click **Deploy**. When it finishes, copy the link into the README.

Do not commit secrets or personal data. If the app needs credentials later, store them in the platform's secrets settings, not in the repository.

## 8.5 Updating the Data

1. Collect new vacancies from approved sources and save them in `data/raw/`.
2. Clean them following the [Data Dictionary](04-data-dictionary.md) and update `data/processed/jobs.csv`.
3. Run `pytest` and open the app to check the vacancy count and charts.
4. Commit and push. The hosted app updates automatically.

Refresh the data regularly, because vacancies expire. Show the `date_collected` range on the dashboard so users know how current it is.

## 8.6 Project Maintenance Checklist

- [ ] Data refreshed and `date_collected` updated
- [ ] Skill alias list reviewed for new spellings
- [ ] Tests pass
- [ ] README and screenshots are current
- [ ] No personal data in the repository

## 8.7 Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError` | Packages not installed | Run `pip install -r requirements.txt` |
| `FileNotFoundError` for the data file | Wrong path in `load_jobs()` | Check the path and the working folder |
| Chart does not appear | `plotly` missing | Reinstall requirements |
| Changes do not show in the browser | Cached data | Press **C** in the app and choose clear cache, or restart |
| Deployed app fails | Missing file or package in the repository | Check the deployment logs and `requirements.txt` |
