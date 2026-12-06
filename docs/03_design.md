# Design

## Sitemap and wireframes

The one-page sitemap and desktop/mobile wireframes are in docs/diagrams/. Section order: intro, education, subjects, activities, projects, plans, contact, privacy.

## Editable UML

docs/diagrams/language-sequence.mmd and components.mmd contain the sequence and component diagrams.

## Architecture

src/index.html has semantic sections and navigation. src/style.css provides the monochrome responsive layout. src/content.js holds all three translations. src/app.js changes html lang and metadata, manages the mobile menu, and validates the mailto form. Only the language choice is saved in localStorage.

## Decisions and trade-offs

1. Static files instead of a framework reduce hosting setup and runtime dependencies. Small modules and data-i18n keys compensate for less component tooling.
2. One page preserves the reader's section on language change and keeps translations aligned. It is longer; anchors and a mobile menu help navigation.
3. Mailto avoids storing messages or secrets. Delivery depends on the visitor's email client; direct contact links provide a fallback.

No external UI component is reused.
