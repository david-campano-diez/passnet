# PassNet

PassNet is a modular, responsive web application built as a collaborative team project to connect, organize, and manage information clearly across devices.

## Project Structure

```text
passnet/
├── assets/          # Images, icons, and static media
├── css/
│   ├── global.css   # Design tokens, reset, layout, header/footer, shared components
│   ├── home.css     # Styles specific to index.html
│   ├── faq.css      # Styles specific to public/faq.html
│   └── contact.css  # Styles specific to public/contact.html
├── data/            # Data files
├── js/              # JavaScript modules
├── public/
│   ├── faq.html     # Frequently Asked Questions page
│   └── contact.html # Contact page
├── index.html       # Main homepage
├── 404.html         # Custom error page for GitHub Pages
└── README.md        # Project documentation
```

## Key Features

- **Modular CSS Architecture:** Centralized design tokens (`:root` variables) in `css/global.css` paired with page-specific stylesheets.
- **Responsive Design:** Mobile-first approach using CSS Grid and Flexbox to adapt smoothly to desktop, tablet, and mobile screens.
- **Consistent Navigation:** Shared header and footer structure across pages, using relative paths (`../`) inside `/public/`.
- **Custom 404 Page:** Integrated `404.html` automatically served by GitHub Pages on broken or invalid URLs.
- **English-Language UI:** Consistent `lang="en"` attribute and English interface throughout the site.

## How to Run Locally

1. Clone the repository: `git clone <your-repository-url>`
2. Open the project folder in VS Code.
3. Open `index.html` in your browser (or use the **Live Server** extension).

## Team Git Workflow

```bash
git pull
git add <file-name>
git commit -m "feat: concise description in English"
git push
```