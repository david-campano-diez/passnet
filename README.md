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

### Why we chose Jaime as CEO and CTO

We chose Jaime as **CEO** because he had experience leading groups as a volunteer teacher and a camp counsellor. Teaching English and maths to young children taught him to explain ideas clearly, while organising camp activities gave him practice coordinating a group and taking responsibility for its safety. Those skills help him set priorities and make sure everyone on the team understands them.

We chose him as **CTO** because he loves technology and enjoys figuring out why something is not working. For example, when the navigation looked different from one page to another, he investigated how the stylesheets interacted and tested the fix on desktop and mobile.

Jaime took on the extra workload because he enjoys a challenge. Combining the two roles meant balancing the team's priorities with hands-on work on the website.

### Why we chose Rodrigo as CPO

We chose Rodrigo as **CPO** because his studies in Mathematical Engineering and Computer Engineering gave him a useful perspective on both the passing network and the software behind it. His challenge was to explain what a coach could do with the data. On the Product page, he showed how a coach could go from recording passes to reading the map and choosing a training exercise. Rodrigo focused on how the product works while Jorge handled pricing.



### Why we chose Yahia as CMO

We chose Yahia as **CMO** because of his experience in entrepreneurship, startup marketing and digital communications. His background in running an online clothing business helped him understand customer needs and brand positioning. He applied these skills by expanding the Blog, improving the Partners page and identifying the strategic value of potential partnerships. His main objective is to communicate PassNet's value to grassroots football clubs and youth academies.


### Why we chose Laura as COO

We chose Laura as **COO** for her organisational skills, her ability to work with others and her interest in football. We asked her to look after the questions a club might have before getting in touch. Giving her responsibility for both the FAQ and the contact form helped keep the privacy notice consistent with how the form works. It checks entries in the browser without sending or storing them.

### Why we chose Jorge as CFO

We chose Jorge as **CFO** because he enjoys maths and has the organisational skills to keep track of costs and pricing across three plans. He put those skills to use by estimating the cost of serving a club, the margin on each subscription and the number of paying clubs needed to break even. His programming skills also helped him build the pricing section of the website.

### Why we chose David as Lead Designer and UX/UI Lead

We chose David as **Lead Designer and UX/UI Lead** because he enjoys interface design and front-end development and knows how to build responsive layouts with HTML and CSS. He turned his choices of colours and typography into shared styles and created a reusable profile template. That let each team member build their own page while keeping the same layout across the site.

## 3. Navigation Map (Sitemap) & Project Structure

### Navigation Map

```text
Home (index.html)
├── Product (public/product.html)
├── About (public/about.html)        # Links to the same six profiles as Team
├── Team (public/team.html)
│   ├── Jaime Caruana Balboa (public/jaime.html)
│   ├── Rodrigo Ariza Dopico (public/rodrigo.html)
│   ├── Yahia Borhane Assas (public/yahia.html)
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
│   ├── yahia.html       # Chief Marketing Officer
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

- **HTML5:**
  - **Page structure:** We chose static HTML so visitors can explore PassNet and compare plans without signing in. Each page uses `<header>`, `<nav>`, `<main>` and `<footer>` to separate navigation from the main content. We set `lang="en"` to identify the language of the site.
  - **Navigation and accessibility:** The `aria-current` attribute identifies the active menu item. Each Blog post has its own `<article>`, and the pricing table uses `<th scope="col">` for plans and `<th scope="row">` for features. These headings help screen readers associate each value with the right plan and feature.
  - **Relative links:** Pages in `public/` link directly to one another and use `../` to reach shared files one level above. This lets visitors open the site under the GitHub Pages project path or from a fully extracted project folder.
- **CSS3 (Modular Architecture & Design System):**
  - **`css/global.css`:** Every page loads this stylesheet. We use `:root` variables for colours, fonts, spacing, border radii and shadows, and shared rules for margins, headers and footers.
  - **Responsive design:** Flexbox aligns the logo and navigation menu. CSS Grid lets the Partners cards move from two columns to one as the screen narrows. Media queries adjust the layout for smaller screens.
  - **Page-specific stylesheets:** We keep pricing rules in `css/pricing.css` and profile styles in `css/member.css` so changes to the pricing table stay separate from profile layouts. We learned that later CSS rules can override shared styles and that copies of the same header can differ. We therefore compared the rendered pages manually as well as checking the code.
- **Graphics & Documents:**
  - **Passing map:** We used SVG for the passing network so the lines stay sharp as the diagram resizes. The caption on About explains that thicker lines represent more passes exchanged between two players, counting both directions.
  - **Images and CVs:** We store team photographs in `assets/images/` and downloadable PDF CVs in `assets/docs/`. Alternative text describes meaningful images for visitors who cannot see them.
- **Client-Side JavaScript:**
  - **Pricing:** When Product loads and whenever the visitor changes the **Pay yearly** checkbox, `showPrices()` in `js/pricing.js` reads each price’s `data-monthly` or `data-yearly` value and updates its `textContent`. The plan cards and comparison table store their own values, so we need to check both billing periods in both places whenever a price changes.
  - **Contact form:** The submit handler in `js/contact.js` calls `preventDefault()` to stop the browser from sending the form. It trims leading and trailing spaces before calling `checkValidity()` so a message containing only spaces counts as empty. If validation fails, `reportValidity()` highlights the field and the page displays feedback. Valid entries trigger a demo confirmation and `form.reset()`. A real enquiry service would need a server and a plan for processing and protecting the information it receives.
- **Git, GitHub Pages & ZIP Packaging:**
  - **Version control and hosting:** Git records the team’s changes in commits. GitHub Pages serves the HTML, CSS, JavaScript and assets directly from the project, so visitors need only a browser.
  - **Python:** We use Python only to build the ZIP. The script `tools/package.py` embeds local resources in a standalone preview, keeps the tracked project files under `passnet/` and exports the Git commit history to `changes.log`. Embedding resources makes the preview larger, but it lets compatible archive viewers open a single HTML file without extracting the other files first. We rebuild the ZIP after the final commit so the source files and log reflect the same revision.
- **AI-Assisted Development:**
  - **Code and diagrams:** We used AI to help generate code and diagrams, organise navigation menus and identify broken links. We reviewed the suggested changes against each page’s requirements and tested the results in the browser.
  - **Presentation:** We also used AI to help refine the wording of our presentation.
  - **Reviewing a proposed fix:** For the custom 404 page, we checked how the browser resolved links when the missing address was inside a subfolder. Setting `<base href="/passnet/">` makes the browser resolve relative links from the project root on GitHub Pages. We tested the styling and the Home link from a missing profile address. Since the base path depends on the repository name, we would need to review it if the repository were renamed.


## 5. Partner Selection

We chose four [prospective partners](public/partners.html) whose expertise complements PassNet's mission of making football analytics accessible to grassroots clubs and youth academies.

Our selection is based on their relevance to football technology, potential value for coaches and opportunities for future product development.

1. **[Veo](https://www.veo.com/)** — Veo provides automated sports cameras for recording football matches. Its technology could help coaches verify passing events, improve data accuracy and review tactical situations that are difficult to observe from the touchline.

2. **[Hudl](https://www.hudl.com/)** — Hudl provides video and performance analysis tools. Combining match footage with PassNet's passing networks could help coaches identify isolated players, understand tactical decisions and communicate improvements to their teams.

3. **[Sportmonks](https://www.sportmonks.com/)** — Sportmonks provides football statistics and match data through its API. Its data could complement PassNet's match reports, support performance comparisons and contribute to future analytical features, subject to data availability and licensing.

4. **[Catapult](https://www.catapult.com/)** — Catapult develops player tracking and sports performance technology. Its data could complement passing networks by providing additional information about player movement, positioning and physical performance.

Together, these four companies cover complementary areas of football technology: match recording, video analysis, football data and player tracking. Their expertise could support PassNet's future development and strategic growth.

These companies are prospective partners selected for academic purposes. PassNet currently has no formal agreements or implemented integrations with them.


## 6. Description of Our Team Work

As indicated by the repository, David created the initial set-up including the home page, team information and branded ‘problem’ page. These provided a foundation for others to add their own pages.

Laura created the FAQ and legal information and the contact form. She also coordinated to make page layouts correspond with Product. Jorge created the pricing plan and explained the business model. Rodrigo composed information relating to products, core features, workflow and coaching scenarios. To combine everyone’s work on Product, both the feature comparison and billing switch were made to match the published prices.

Jaime created the ‘About’, ‘Blog’ and ‘Partners’ pages and added both the home page map and feature overview. He also enhanced the plan comparison and worked on menus, problem pages and zipped tests. As noted, David, Laura, yahia, Jorge, Rodrigo and Jaime also created their own pages.



Yahia created his personal CMO profile, added his CV, photographs and GitHub profile link, and updated his profile picture on the homepage. He expanded the Blog with educational and marketing content aimed at grassroots coaches and youth academies. He also improved the Partners page and updated the README with the justification and strategic value of the four prospective partners.



- The repository was organized following a clean static web archetype so all members can work in parallel on separate pages and stylesheets.
- Every team member has made at least **five separate pushes** to the repository.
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

The question we found most useful was which teammates a player connects. If nearly every move from defence to attack passes through one midfielder, what happens when an opponent marks that player closely? A simple pass log can reveal that pattern, but the coach needs match context to judge whether it reflects a deliberate tactic or a lack of alternatives.

Our next test would be to ask a grassroots coach to record the passes in one half, interpret the resulting map and choose a training exercise. For example, the coach might ask the team to practise building an attack through either full-back. We would ask how much of the game the coach could follow while logging passes and which detail on the map influenced the choice of exercise.

Dividing the site by page gave us room to work independently. We learned that shared navigation, prices and asset paths still needed a joint review because a change on one page could affect what visitors found on another. Static hosting made the demo easy to publish, but a sample report alone could not tell us how long it would take a coach to produce one after a real match.

Our main development lesson was to test the whole journey from the published homepage. We now consider a route complete only when a visitor can follow it to the intended destination and view the image, read the sample report or open the correct CV.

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
3. Open `index.html` in your browser.
