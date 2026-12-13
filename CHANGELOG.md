# Release history

## [Unreleased]

- Hide the daily figures explanatory caption from the Overview dashboard.
- Correct desktop report preview alignment within the full report card.
- Center and reduce the desktop daily report preview without changing mobile or the downloaded JPEG.
- Fix missing-glyph boxes in daily reports when the host uses Pillow's fallback font.
- Regenerate the daily report image on each app rerun so downloads cannot retain an outdated layout.
- Display and download the same daily seva report in an orange, burgundy, and gold book-marathon layout; retain report data and category shares in a text view.
- Fix Google Sheets sync and connection checks when added or reordered columns shift required headers.
- Keep long leaderboard names inside their cards on mobile screens.
- Allow the existing Lists stock-update instruction without importing it as a book; retain it in the snapshot and report a warning.
- Correct daily and overall reporting for Srimad Bhagavatam and Caitanya Caritamrita book sets and rename the Bhagavatam category.

## [1.13.0] - 2026-12-11

- Redesign the dashboard with a branded hero banner, KPI card grid, Seva readiness summary, target-progress donut, and card-based analytics
- Show Copies distributed by date as a shaded area chart with straight green lines and labeled solid markers, restyle the remaining charts, and rename Collection received to Laxmi received
- Replace the Top 10 devotees table with a ranked leaderboard with target-progress bars, and rebuild Daily reports as an analytics card (KPIs, category table with share of overall, marathon progress, Shastra Daan and Lakshmi totals)
- Restyle the downloadable daily report JPEG with the dashboard's forest-green and gold theme, and cache its rendering to speed up reruns
- Remove the redundant sidebar refresh and report-image preview while retaining dashboard refresh and JPEG download
- Centralize the forest-green, warm-gold, and cream design tokens and reusable presentation components; load Poppins and Inter web fonts from Google Fonts
- Restyle the sidebar with icons, gold group labels, and a clear active-page indicator; adapt the hero, header, and analytics cards to tablet and mobile widths
- Preserve the application name, tagline, portrait, exact quote and attribution, Mahamantra, calculations, integrations, and data behavior
- Add a color-coded seva-readiness table ordered by lowest availability, using Lists Available Stock and recent distribution rates
- Remove spreadsheet-synced response and submission rows that are no longer present in their source tabs
- Hide internal sales row IDs and preserve submitted order for book lines
- Make dashboard charts larger, labeled, and stationary, using bars for daily Laxmi and Shastra Daan values; include synced submission Shastra Daan totals

## [1.12.0] - 2026-11-24

- Restore catalogue inventory summary cards alongside the flexible Lists table
- Display the synced Lists tab as a read-only table that follows renamed and added columns
- Fix rupee symbol rendering in downloadable distribution reports across platforms

## [1.11.0] - 2026-11-22

- Show the 10 most recently active devotees with cumulative sales through today, ordered by latest distribution date
- Add daily and cumulative category distribution reports, bounded by configured target dates, with a JPEG download
- Match imported devotee names without regard to case or excess whitespace
- Update the README for the hosted Streamlit app and clarify local versus hosted storage behavior

## [1.10.0] - 2026-11-16

- Read the configured spreadsheet URL from service-account secrets for catalogue, response, and submission syncs, with a built-in fallback
- Accept rupee-formatted catalogue prices from spreadsheet CSV exports
- Expand the dashboard layout to prevent page headings and descriptions from clipping
- Update dashboard branding, About text, and server-storage wording for hosted use

## [1.9.0] - 2026-11-13

- Add a Streamlit Community Cloud entry point and deployment guidance
- Embed the IBC Sarjapur entry form and sync the live `Lists`, `responses`, and `submissions` workbook tabs
- Display book-level responses and submission summaries, preserving sheet-reported prices, amounts, points, and totals
- Support private Google Sheets access with server-side service-account credentials
- Remove the response CSV upload page; website responses sync directly from the workbook
- Make the spreadsheet the only catalogue source in the UI; remove local editing, book creation, catalogue CSV controls, and historical price refresh action

## [1.8.0] - 2026-11-12

- Add optional, inclusive start and end dates for overall target progress
- Escape formula-leading text in downloadable sales and import-history CSVs
- Clarify duplicate-only and rejected-row CSV import results
- Ignore local `.env` settings in Git

## [1.7.0] - 2026-11-01

- Support coded book-line entries, book tags, reported collection and Shastra Daan
- Validate submission totals and refresh dashboard donation metrics
- Apply a coordinated color palette to dashboard charts
- Add merge-based CSV catalogue upload for book names, prices, and optional metadata

## [1.6.1] - 2026-10-25

- Give distribution trend charts a dedicated full-width row

## [1.6.0] - 2026-10-25

- Expand dashboard with daily comparisons and distribution insights

## [1.5.0] - 2026-10-25

- Add devotee analytics and refresh historical prices from the catalogue

## [1.4.1] - 2026-10-25

- Recognize Devotee sales uploads and show import results

## [1.4.0] - 2026-10-25

- Support fractional point values and improve cold-start reliability

## [1.3.0] - 2026-10-25

- Replaced the Overview subtitle with the requested book-distribution quote

## [1.2.0] - 2026-10-25

- Added the local Srila Prabhupada portrait and book icon

## [1.1.0] - 2026-10-25

- Added the Hare Krishna maha-mantra to Overview and automated semantic-version releases

## [1.0.0] - 2026-10-25

- Initial local-first book distribution dashboard release.
