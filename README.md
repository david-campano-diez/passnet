# PassNet — Design Detailed Document (DDD)

PassNet is a modular, responsive web application created by a collaborative student team to present our startup, product value proposition, business model, partners, and team profiles.

## Live Demo & Repository

- **Live Web Application (GitHub Pages):** https://david-campano-diez.github.io/passnet/
- **GitHub Repository:** https://github.com/david-campano-diez/passnet

## 1. Product Design

- **Concept & Problem Solved:** PassNet is a platform for modest football clubs and youth academies that cannot afford expensive analytics tools. 
- **Target Audience & User Need:** A coach can upload passes from a match and gets: the team's passing network graph. The key players and best connections and a report to prepare for the next match. Thanks to this, the team's performance will be able to improve.
- **Value Proposition:** PassNet doesn't need expensive hardware, data can be collected by a person, less accurate, but cheaper. More affordable web-based pricing. Translating mathematical data into football-specific insights. Enhanced privacy for players. 

### Business Model

PassNet works as a subscription with three plans:

| Plan | Price | Includes |
| :--- | :--- | :--- |
| Coach | Free | 1 team, 2 match reports a month |
| Club | €15/month or €150/year | 1 team, unlimited match reports |
| Academy | €39/month or €390/year | Up to 8 teams |

The free plan lets coaches try PassNet before paying, and the prices are low because our users are small clubs.

**Estimates for one monthly Club customer:** it costs us about €3 a month to serve, leaving a €12 margin. Getting that customer costs about €60, which we recover in 5 months. If they stay 20 months, they bring in €240 of margin. With €300 of fixed costs a month (without salaries), we would break even with 25 Club customers.

## 2. Role Assignment Criteria

Each team member was assigned a startup role based on individual skills, interests, and balanced workload:

| Member | Role | Main Responsibilities |
| :--- | :--- | :--- |
| **Jaime Caruana Balboa** | CEO & CTO | Overall vision, strategy, technical architecture, and engineering roadmap. |
| **Rodrigo Ariza Dopico** | CPO | Product vision, user needs, feature prioritization, and product-market alignment. |
| **Yahia Borhane Assas** | CMO | Brand positioning, growth, audience acquisition, marketing campaigns, and communications. |
| **Laura García de Vinuesa Fernández** | COO | Day-to-day operations, internal workflows, documentation, and execution efficiency. |
| **Jorge Vila Pascual** | CFO | Budgeting, financial planning, pricing plans, and unit economics. |
| **David Campano Díez** | Lead Designer / UX-UI Lead | Brand identity, visual design system, CSS architecture, homepage layout, and interface usability. |

## 3. Navigation Map (Sitemap) & Project Structure

### Navigation Map

```text
Home (index.html)
├── Product (public/product.html)
├── About (public/about.html)        # Links to the same six profiles as Team
├── Team (public/team.html)
│   ├── Jaime Caruana Balboa (public/jaime.html)
│   ├── Rodrigo Ariza Dopico (public/rodrigo.html)
│   ├── Yahia Borhane Assas (public/yahia.html, planned)
│   ├── Laura García de Vinuesa Fernández (public/laura.html)
│   ├── Jorge Vila Pascual (public/jorge.html)
│   └── David Campano Díez (public/david.html)
├── Partners (public/partners.html)
├── Blog (public/blog.html)          # Links to Product and About
├── FAQ (public/faq.html)            # Links to Product and Contact
└── Contact (public/contact.html)

Missing URL → 404.html → Home
```

### Project Structure

```text
passnet/
├── assets/
│   ├── images/          # Team photos, PassNet logo, and passing map
│   └── docs/            # Downloadable PDF CVs
├── css/
│   ├── global.css       # Design tokens (:root), reset, layout, shared header/footer
│   ├── home.css         # Styles specific to index.html
│   ├── product.css      # Product walkthrough and use cases
│   ├── pricing.css      # Pricing table and billing controls
│   ├── about.css        # Company story and passing network explanation
│   ├── team.css         # Organizational chart
│   ├── member.css       # Shared profile layouts and photo galleries
│   ├── partners.css     # Partner cards
│   ├── blog.css         # Featured article and posts
│   ├── faq.css          # Styles specific to public/faq.html
│   └── contact.css      # Styles specific to public/contact.html
├── data/                # Static JSON data files (optional)
├── js/                  # Client-side JavaScript modules
│   ├── contact.js       # Form validation and feedback
│   └── pricing.js       # Monthly and annual price switching
├── public/
│   ├── product.html     # Product details, features, and pricing
│   ├── about.html       # Mission, vision, company story, and profile links
│   ├── team.html        # Organizational chart and links to member pages
│   ├── jaime.html       # CEO and CTO
│   ├── rodrigo.html     # Chief Product Officer
│   ├── laura.html       # Chief Operating Officer
│   ├── jorge.html       # Chief Financial Officer
│   ├── david.html       # Lead Designer and UX/UI Lead
│   ├── partners.html    # Four prospective football technology partners
│   ├── blog.html        # News, updates, and case studies
│   ├── faq.html         # Frequently asked questions and legal notices
│   └── contact.html     # Contact / demo request form (client-side validation)
├── tools/
│   └── package.py       # Portable ZIP preview, project files, and Git history
├── index.html           # Main landing page
├── 404.html             # Custom error page for GitHub Pages
├── LICENSE              # Project license
├── .gitignore           # Excluded OS/editor temporary files
└── README.md            # Design Detailed Document (DDD)
```

## 4. Technologies Used

- **HTML5:** Semantic structure (`<header>`, `<main>`, `<section>`, `<article>`, `<footer>`) with consistent `lang="en"` attributes and accessible relative paths (`../` inside `/public/`).
- **CSS3 (Modular Architecture & Design System):**
  - **`css/global.css`:** Acts as our centralized design system. Defines global CSS variables (`:root` for the corporate color palette, typography, spacing, and shadows) as well as shared styles for the common `header` and `footer` components.
  - **Page-specific stylesheets:** Each key view has its own dedicated CSS file (`css/home.css`, `css/contact.css`, `css/faq.css`, `css/team.css`, `css/member.css`) to keep the codebase clean, modular, and easy to maintain across team members.
  - **Responsive Design:** Implemented flexible layouts using **Flexbox** and **CSS Grid**, combined with media queries to ensure a seamless experience across both mobile and desktop screens.
- **Client-Side JavaScript:** Used for interactive components and client-side form validation without requiring a backend server.
- **Git & GitHub Pages:** Used for version control, incremental team collaboration, and static web hosting.

## 5. Partner Selection

We chose four [prospective partners](public/partners.html) whose tools complement PassNet’s passing networks. This academic project has no agreements with these companies.

1. **[Veo](https://www.veo.com/)** — Full-pitch footage would help grassroots coaches verify pass sequences they missed from the touchline.
2. **[Hudl](https://www.hudl.com/)** — Video review would let teams connect a pattern on a passing map to specific decisions players made on the pitch.
3. **[Sportmonks](https://www.sportmonks.com/)** — Match statistics provide a reference for explaining what a network adds to a pass total, such as which players link defence and attack.
4. **[Catapult](https://www.catapult.com/)** — Tracking data would help coaches distinguish a lack of movement from a lack of service when a player appears isolated.

## 6. Description of Our Team Work

As indicated by the repository, David created the initial set-up including the home page, team information and branded ‘problem’ page. These provided a foundation for others to add their own pages.

Laura created the FAQ and legal information and the contact form. She also coordinated to make page layouts correspond with Product. Jorge created the pricing plan and explained the business model. Rodrigo composed information relating to products, core features, workflow and coaching scenarios. To combine everyone’s work on Product, both the feature comparison and billing switch were made to match the published prices.

Jaime created the ‘About’, ‘Blog’ and ‘Partners’ pages and added both the home page map and feature overview. He also enhanced the plan comparison and worked on menus, problem pages and zipped tests. As noted, David, Laura, Jorge, Rodrigo and Jaime also created their own pages.

- The repository was organized following a clean static web archetype so all members can work in parallel on separate pages and stylesheets.
- Every team member contributes incrementally with at least **five separate pushes** to ensure proper version tracking.
- Shared header and footer components maintain visual and navigation consistency across the entire application.

### Team Git Workflow

For common files, individuals first examine the most up-to-date version from the relevant branch and then add only those files which they wish to modify. They then check differences before committing and pushing their modifications. Again, the online version is also checked since files may be present on a user’s computer without being recognised by Git.

```bash
git pull
git add <file-name>
git commit -m "feat: concise description in English"
git push
```

## 7. Problems During Development

- **File paths & extensions:** Fixed mismatches between relative paths (e.g., `assets/images/david.jpeg` vs. `.jpg`) and verified `../` paths inside `/public/` pages.
- **Git synchronization & merge conflicts:** Resolved by adopting a `git pull` before every commit and working on modular CSS/HTML files.
- **Responsive layout:** Standardized image sizing (`object-fit: cover`) and card grids to prevent visual distortion on different screen sizes.
- **Photo cropping & framing in galleries/profiles:**
  - *Problem:* Team member photos had different aspect ratios, causing cards to deform or awkwardly crop subjects.
  - *Solution:* Applied `object-fit: cover` / `object-fit: contain` combined with `object-position` inside fixed-height containers to preserve proportions without distortion.
- **Visual consistency of the logo and navigation bar:**
  - *Problem:* Navigating between root pages (`index.html`) and subpages inside `/public/` occasionally broke relative logo links or visual alignment.
  - *Solution:* Standardized relative paths (`../` inside `/public/`) and unified shared CSS classes and transitions for the navigation bar across the entire site.
- **Missing links in the navigation menu:**
  - *Problem:* Some pages used an older menu that omitted Blog and Partners, so visitors had to return to Home to reach those sections.
  - *Solution:* Used the homepage menu as the reference for all eight destinations and their order. On individual profiles, we highlighted Team to show which section the visitor was in.
- **Unstyled 404 page on nested URLs:**
  - *Problem:* GitHub Pages kept the missing URL in the address bar. For a missing page inside `public/`, the browser looked for the stylesheet in `public/css/`, leaving the error page unstyled.
  - *Solution:* Added `<base href="/passnet/">` to `404.html` so styles, images and navigation links resolve from the project root. A script removes the base when opening the file locally or serving it outside `/passnet/`.
- **Missing styles and images in ZIP previews:**
  - *Problem:* Some archive viewers opened only `index.html` in a temporary folder, leaving the browser unable to load the accompanying CSS and images.
  - *Solution:* Added an online fallback for missing homepage assets and created `tools/package.py` to embed local resources in a standalone offline preview while preserving the original project files in the ZIP.
  
## 8. Conclusions

Building PassNet allowed the team to combine startup planning with practical web development skills. Using a modular CSS architecture and an incremental Git workflow made collaboration smoother, improved code organization, and prepared the project for reliable deployment on GitHub Pages.

## How to Run Locally

### Opening an archive

Extract the entire project before opening its `index.html`. Some archive viewers
copy only the selected HTML file into a temporary folder. If the homepage cannot
find the local styles, it tries to load the published styles and images from
GitHub Pages. This fallback needs internet access and may show older assets.

For a portable ZIP, run `python tools/package.py ../PassNet.zip` from the repository
root with Python 3 and Git. Choose a new output filename for each build.
The ZIP contains a standalone `index.html` preview, a `passnet/` folder with the
tracked working files, and `changes.log` from Git. It excludes the private `.git`
directory. Open the top-level preview directly or extract everything to edit the
source. The preview embeds local styles, scripts, images and CVs. Google Fonts
use fallback fonts offline. Rebuild the ZIP after any changes.

### From a checkout

1. Clone the repository: `git clone https://github.com/david-campano-diez/passnet.git`
2. Open the project folder in VS Code.
3. Open `index.html` in your browser (or use the **Live Server** extension).
