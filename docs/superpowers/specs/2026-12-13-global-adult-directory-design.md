# Websitewire Global Adult Platform Directory — Design

## Purpose
Build a worldwide informational directory for adults to discover lawful 18+ platforms and visit their official websites.

## Goals
- Cover adult video, creator subscription, live cam and adult dating categories.
- Give each listed platform a dedicated informational page.
- Show official URL, category, country availability, age requirements, safety/privacy details and last-checked date where reliable information exists.
- Support search by platform name, category and country.
- Use official sources and avoid unsupported claims.

## Non-goals
- Do not host explicit videos, images or user-generated content.
- Do not create accounts, payments, streaming or messaging features.
- Do not claim exhaustive coverage or guaranteed platform verification.

## Safety and editorial rules
- Include only lawful adult-only services with consent-based policies.
- Exclude services associated with minors, exploitation, trafficking or non-consensual intimate content.
- Check local laws and country availability before making country-specific claims.
- Use official platform sources for links and policy information.
- Clearly label unknown or unconfirmed details.

## Approaches considered
1. One large directory page: quickest, but difficult to navigate and weak for detailed information.
2. Dedicated platform pages with a shared JSON directory: recommended; supports useful individual pages and searchable structured data.
3. A database-backed dynamic application: more complex and unnecessary for the current static HTML project.

## Selected approach
Use the existing HTML, CSS and JavaScript project. Keep platform records in data/platforms.json, create a dedicated page for each approved listing, and connect category and country pages to relevant listings.

## Constraints
- Preserve the existing domain and repository.
- Do not change DNS or hosting configuration.
- Avoid unnecessary dependencies.
- Do not publish unverified listings.
- Validate JSON, JavaScript, links and sitemap before publishing.

## Success criteria
A visitor can browse the four categories, open a platform information page, see clearly sourced details and follow its official link. Search can find platforms by name, category and country.
