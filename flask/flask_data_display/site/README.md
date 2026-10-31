# People Directory

A lightweight dashboard for the people dataset. It uses plain HTML, CSS, and JavaScript, with no build step, Python install, or third-party runtime dependency.

## Open it on your computer

Open `index.html` in a browser. The dashboard works offline. Use the search field, city filter, or column headings to explore the data. Use **Download CSV** to save a copy.

## Publish it online with GitHub Pages

1. Push this repository to GitHub.
2. Open the repository's **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**.
4. Choose the `main` branch and `/ (root)` folder, then save.
5. After GitHub Pages finishes deploying, visit:
   `https://<your-github-username>.github.io/<repository-name>/flask_data_display/site/`

GitHub Pages is public. Only publish this dataset if you have permission to share its contents.

## Update the dataset

Edit the `people` list near the top of `app.js`, keeping each record in the form `{ name: "Name", age: 30, city: "City" }`. Also update `data.csv` so the downloadable file stays in sync. The summary cards, search, city filter, sorting, and table update from the `people` list.
