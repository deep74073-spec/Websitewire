# Global Adult Platform Directory Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox syntax for tracking.

**Goal:** Build a searchable global informational directory with dedicated pages for approved adult-only platforms.

**Architecture:** Keep platform records in `data/platforms.json`. Use the existing static HTML, CSS and JavaScript structure, plus a small Python standard-library build script to generate individual platform pages. Category and country pages will display only matching records.

**Tech Stack:** HTML, CSS, vanilla JavaScript, JSON, Python standard library.

**Spec:** `docs/superpowers/specs/2026-12-13-global-adult-directory-design.md`

## Global Constraints

- Preserve the existing domain and repository.
- Do not change DNS or hosting configuration.
- Avoid unnecessary dependencies.
- Do not publish unverified listings.
- Validate JSON, JavaScript, links and sitemap before publishing.
- Do not host explicit media or user-generated content.
- Exclude services associated with minors, exploitation, trafficking or non-consensual intimate content.
- Use official sources and label unknown information clearly.

## Review Focus

- Invalid or malformed JSON must produce a clear validation failure.
- Missing or malformed platform fields must not create broken pages.
- External platform links must use HTTPS; unsafe URL schemes must never become clickable links.
- Unknown country or category values must not create incorrect directory matches.
- Empty directory data must show a useful empty state, not fake listings.

---

### Task 1: Define and validate the platform data

**Files:**
- Modify: `data/platforms.json`
- Create: `scripts/validate-platforms.py`
- Create: `tests/test_platforms.py`

**Interfaces:**
- Data root: `directory`, `version`, `platforms`.
- Each platform record: `slug`, `name`, `url`, `category`, `countries`, `description`, `age_policy`, `privacy_safety`, `payment_info`, `sources`, `last_checked`.
- Allowed categories: `adult-video`, `creator-subscription`, `live-cam`, `adult-dating`.
- The validator exits with code 0 for valid data and non-zero for invalid data.

- [ ] **Step 1:** Write tests for valid empty data, missing required fields, duplicate slugs, invalid categories and non-HTTPS URLs.
- [ ] **Step 2:** Run `python -m unittest discover -s tests -v` and confirm the new validation tests fail before implementation.
- [ ] **Step 3:** Implement the data validation rules in `scripts/validate-platforms.py` using Python's standard library.
- [ ] **Step 4:** Run `python -m unittest discover -s tests -v` and `python scripts/validate-platforms.py`.
- [ ] **Step 5:** Commit the validated schema and tests.

### Task 2: Build individual platform information pages

**Files:**
- Create: `templates/platform-page.html`
- Create: `scripts/build-platform-pages.py`
- Create: `platforms/` generated output directory
- Modify: `css/style.css`

**Interfaces:**
- Input: validated records from `data/platforms.json`.
- Output: `platforms/<slug>/index.html` for each approved record.
- The build script must escape text inserted into HTML and accept only validated HTTPS official URLs.

- [ ] **Step 1:** Write tests for generated page paths, escaped text, official links and empty data.
- [ ] **Step 2:** Run the tests and confirm they fail before implementation.
- [ ] **Step 3:** Create the reusable HTML template with platform name, category, availability, age policy, privacy/safety, payment information, sources and last-checked date.
- [ ] **Step 4:** Implement the Python page generator.
- [ ] **Step 5:** Run tests and generate pages from the current database. With no records, no fake platform page should be generated.
- [ ] **Step 6:** Commit the generator and template.

### Task 3: Connect category and country directory pages

**Files:**
- Create: `js/directory.js`
- Modify: `categories/international.html`
- Modify: `categories/live.html`
- Modify: `categories/dating.html`
- Modify: relevant country `index.html` pages
- Modify: `css/style.css`

**Interfaces:**
- Input: `/data/platforms.json`.
- Category pages filter by the four approved category identifiers.
- Country pages filter by country identifiers.
- Each result links to its generated `/platforms/<slug>/` page.

- [ ] **Step 1:** Define and test category and country filtering against sample records.
- [ ] **Step 2:** Implement safe DOM rendering with `textContent` and validated local page paths.
- [ ] **Step 3:** Connect the relevant category and country pages to the shared directory script.
- [ ] **Step 4:** Confirm empty states work and no unverified entries appear.
- [ ] **Step 5:** Commit the directory listing changes.

### Task 4: Improve search

**Files:**
- Modify: `js/search.js`
- Modify: `search.html`

**Interfaces:**
- Search fields: platform name, description, category, countries and keywords/tags when present.
- Platform results link to `/platforms/<slug>/`.
- Existing category and country navigation results remain available.

- [ ] **Step 1:** Test matching by name, category, country and description.
- [ ] **Step 2:** Test empty queries, no matches, missing optional fields and unsafe URL input.
- [ ] **Step 3:** Implement safe search result rendering and HTTPS/local-path link restrictions.
- [ ] **Step 4:** Run `node --check js/search.js` and the search tests.
- [ ] **Step 5:** Commit search changes.

### Task 5: Sitemap, metadata and final verification

**Files:**
- Modify: `sitemap.xml`
- Modify: `robots.txt` if needed
- Modify: generated platform pages and relevant page metadata

- [ ] **Step 1:** Generate platform pages from validated data.
- [ ] **Step 2:** Update the sitemap with only existing, indexable pages; do not include empty or missing platform pages.
- [ ] **Step 3:** Check canonical URLs, page titles, descriptions, internal links and HTTPS external links.
- [ ] **Step 4:** Run JSON validation, Python tests, JavaScript syntax checks and sitemap XML validation.
- [ ] **Step 5:** Review the final Git diff and confirm no unrelated files or secrets are included.
- [ ] **Step 6:** Commit the completed directory implementation.
- [ ] **Step 7:** Only publish after the user reviews and approves the changes.

## Listing publication rule

A platform may be added only after checking its official website, terms, age requirements, consent and safety policies, privacy information and country availability. Record source URLs and the date checked. Do not describe a platform as verified or available in a country without evidence.
